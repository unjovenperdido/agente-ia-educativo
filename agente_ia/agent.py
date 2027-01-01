"""Bucle principal del agente autónomo (un solo controlador).

Uso:
    python agent.py --simulate --cycles 6        # prueba segura, sin red
    python agent.py --real --execute-untrusted   # modo real (hazlo dentro de una VM/contenedor)
Detener: Ctrl+C o SIGTERM (termina el ciclo actual y guarda el estado).
"""
from __future__ import annotations

import argparse
import json
import logging
import random
import re
import shutil
import signal
import sys
import tempfile
import time
import importlib.util
from pathlib import Path

from analyzer import analyze_repo, local_module_names
from capabilities import run_capabilities
from bench import report as bench_report
from config import STRENGTH, Config
from dashboard import write_status
from db import DB
from deps import prepare_python
from fixer import try_llm_fix
from digest import write_playbook
from memory import recall
from preguntar import responder as responder_con_notas
from planner import adapt, plan
from plugins import TOOLS, run_tools
from skills import apply_skills, record_stub_win, retire_skill_file
from topics import derive_topics, pick_topic, reward_for, seed
from github_client import GitHubClient, ORDENES
from contexto import extraer_contexto
from journal import write_cycle, write_repo_note
from aislamiento import MENSAJE
from sandbox import aislamiento as sandbox_aislamiento, run as sandbox_run
from scoring import passes_hard_filters, score_repo

SMOKE = r'''
import importlib, pathlib, sys
root = pathlib.Path(".").resolve(); bad = 0
names = [p.name for p in root.iterdir() if p.is_dir() and (p / "__init__.py").exists() and not p.name.startswith("test")]
names += [p.stem for p in root.glob("*.py") if not p.stem.startswith("test") and p.stem != "setup"]
if not names:
    print("nada que importar"); sys.exit(0)
for n in names:
    try:
        importlib.import_module(n + (".core" if (root / n / "core.py").exists() else "")); print("ok", n)
    except BaseException as e:
        bad += 1; print("FALLO", n, type(e).__name__, e, file=sys.stderr)
sys.exit(1 if bad else 0)
'''

PY = sys.executable


# ----------------------------------------------------------------------------- estrategias de prueba
def _has_tests(root: Path) -> bool:
    return any(root.rglob("test*.py")) or any(root.rglob("*_test.py"))

# nombre -> (¿aplica a este repo?, constructor del comando dado el intérprete a usar)
STRATEGIES = {
    "unittest":     (lambda r: _has_tests(r), lambda py: [py, "-m", "unittest", "discover", "-s", ".", "-p", "test*.py"]),
    "pytest":       (lambda r: _has_tests(r) and importlib.util.find_spec("pytest") is not None,
                     lambda py: [py, "-m", "pytest", "-x", "-q", "-p", "no:cacheprovider"]),
    "compileall":   (lambda r: True, lambda py: [py, "-m", "compileall", "-q", "."]),
    "import_smoke": (lambda r: True, lambda py: [py, "-c", SMOKE]),
}


def pick_strategy(db: DB, cfg: Config, root: Path, tried: set[str]) -> str | None:
    """Bandido epsilon-greedy: casi siempre la estrategia con mejor historial, a veces explora."""
    options = [s for s, (ok, _) in STRATEGIES.items() if s not in tried and ok(root)]
    if not options:
        return None
    if random.random() < cfg.epsilon:
        return random.choice(options)
    stats = db.strategy_stats()
    # Se pondera por la "fuerza" de la prueba: evita preferir siempre la más fácil de aprobar
    rate = lambda s: STRENGTH[s] * (stats.get(s, (0, 0))[0] + 1) / (stats.get(s, (0, 0))[1] + 2)
    return max(options, key=rate)


def outcome_of(res) -> str:
    """ok | fail | timeout | sin_pruebas. 'Sin pruebas' (pytest exit 5, unittest NO TESTS RAN) no es un fallo del repo."""
    if res.timed_out:
        return "timeout"
    texto = res.stderr + res.stdout
    # Python 3.11 y anteriores devuelven 0 con "Ran 0 tests"; 3.12+ devuelve 5 y "NO TESTS RAN"
    if re.search(r"^Ran 0 tests", texto, re.M) or res.returncode == 5 or "NO TESTS RAN" in texto or "no tests ran" in texto:
        return "sin_pruebas"
    return "ok" if res.returncode == 0 else "fail"


def classify(res) -> tuple[str, str]:
    """Convierte un fallo técnico en una lección en lenguaje claro."""
    text = res.stderr + res.stdout
    if res.timed_out:
        return "timeout", (f"Superó {res.duration}s: probablemente un bucle infinito, espera de entrada "
                           "del usuario o proceso demasiado lento.")
    if "ImportError while loading conftest" in text or "ImportError while importing test module" in text:
        return "dependencias", "Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements)."
    if res.returncode == 5 or "no tests ran" in text.lower():
        return "sin_pruebas", "El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas."
    if "cannot import name" in text or "is not a package" in text:
        return "importacion", "Un import falló: la versión de la librería no coincide con la que el repo espera."
    m = re.search(r"No module named '([\w\.]+)'", text)
    if m:
        return "dependencias", (f"Falta el módulo '{m.group(1)}'. El repo requiere instalar dependencias "
                                "(requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.")
    if "SyntaxError" in text:
        return "sintaxis", "Error de sintaxis: posible versión de Python distinta a la que espera el repo."
    if "AssertionError" in text or "FAIL" in text:
        return "pruebas", "Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta)."
    return "desconocido", "Fallo no clasificado; revisar la salida guardada en el historial de experimentos."


def trial_and_error(cfg: Config, db: DB, log, cycle: int, name: str, repo_dir: Path) -> list[dict]:
    """Prueba estrategias en una copia aislada; corrige y reintenta (p. ej. módulos faltantes)."""
    work = Path(tempfile.mkdtemp(dir=cfg.sandbox_dir))
    root, stubs = work / "repo", work / "_stubs"
    shutil.copytree(repo_dir, root, symlinks=True, ignore_dangling_symlinks=True)
    stubs.mkdir()
    py, extra_pp = prepare_python(cfg, root, log)  # venv con las dependencias declaradas (si install_deps)
    pp = [stubs, *extra_pp]
    local = local_module_names(root)
    results, tried = [], set()
    applied = apply_skills(db, root, stubs, cycle, name)  # habilidades aprendidas, antes de probar
    llm_fixes = 0
    try:
        for _ in range(cfg.max_attempts):
            strat = pick_strategy(db, cfg, root, tried)
            if not strat:
                break
            tried.add(strat)
            db.log_trace(cycle, name, "decision", {"estrategia": strat, "epsilon": cfg.epsilon,
                                                  "habilidades": applied})
            cmd = STRATEGIES[strat][1](py)
            res = sandbox_run(cmd, root, cfg, pp)
            outcome = outcome_of(res)
            db.log_experiment(cycle, name, strat, " ".join(cmd[:4]), res, outcome)
            results.append({"strategy": strat, "outcome": outcome, "duration": res.duration})
            if applied and len(results) == 1:  # primer intento: ¿sirvieron las habilidades aplicadas?
                for sk in applied:
                    if db.skill_use(sk, outcome == "ok"):
                        retire_skill_file(cfg, sk, log)

            # Corrección iterativa: si falta un módulo, crea un stub y reintenta (máx. 2 veces)
            for _fix in range(2):
                m = re.search(r"No module named '(\w+)'", res.stderr + res.stdout)   # sin puntos: 'a.b' no es un módulo suelto
                if outcome != "fail" or not m or m.group(1) in local:
                    break
                (stubs / f"{m.group(1)}.py").write_text("# stub creado por el agente\n")
                res = sandbox_run(cmd, root, cfg, pp)
                outcome = outcome_of(res)
                db.log_experiment(cycle, name, strat + "+stub", " ".join(cmd[:4]), res, outcome)
                results.append({"strategy": strat + "+stub", "outcome": outcome, "duration": res.duration})
                db.log_trace(cycle, name, "correccion", {"modulo": m.group(1), "resultado": outcome})
                if outcome == "ok":
                    record_stub_win(cfg, db, m.group(1), log)  # el arreglo funcionó: suma a la habilidad
                if outcome == "ok":
                    db.add_lesson(cycle, name, "correccion", f"Se creó un stub para '{m.group(1)}' y las pruebas pasaron.")

            # Si una prueba fuerte sigue fallando, el modelo local (si hay) propone un arreglo que se verifica
            if outcome == "fail" and llm_fixes < cfg.max_llm_fixes and STRENGTH.get(strat, 0) >= 0.7:
                llm_fixes += 1
                fixed = try_llm_fix(cfg, db, log, cycle, name, root, cmd, res, strat, pp)
                if fixed:
                    res, outcome = fixed
                    results.append({"strategy": strat + "+llm", "outcome": outcome, "duration": res.duration})

            if outcome == "ok":
                db.add_lesson(cycle, name, "exito", f"La estrategia '{strat}' pasó (fuerza {STRENGTH[strat]}).")
                if STRENGTH[strat] >= 0.7:  # una prueba débil (solo compilar) no basta para dar por validado el repo
                    break
                continue
            cat, text = classify(res)
            db.add_lesson(cycle, name, cat, text)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return results


# ----------------------------------------------------------------------------- utilidades
def dir_size_mb(path: Path) -> float:
    return sum(f.stat().st_size for f in path.rglob("*") if f.is_file()) / 2**20


def enforce_disk_budget(cfg: Config, log) -> None:
    """Los repos temporales se borran siempre; si aun así se supera el presupuesto, se limpian salidas viejas."""
    for d in (cfg.repos_dir, cfg.sandbox_dir):
        for child in d.iterdir():
            shutil.rmtree(child, ignore_errors=True) if child.is_dir() else child.unlink(missing_ok=True)
    if dir_size_mb(cfg.base_dir) > cfg.max_disk_mb:
        log.warning("Presupuesto de disco superado: borrando imágenes antiguas")
        for p in sorted((cfg.outputs_dir / "imagenes").glob("*.png"))[:-5]:
            p.unlink(missing_ok=True)


def refill_queue(cfg: Config, db: DB, gh: GitHubClient, topic: str, log) -> int:
    page = int(db.kv_get(f"page:{topic}", 1))
    vuelta = int(db.kv_get(f"vuelta:{topic}", 0))
    orden = ORDENES[vuelta % len(ORDENES)]
    added = 0
    for r in gh.search(topic, page, orden):
        if passes_hard_filters(r, cfg) and db.add_repo(r, score_repo(r, topic, cfg)):
            added += 1
    db.kv_set(f"page:{topic}", page + 1 if page < 10 else 1)  # GitHub limita la búsqueda a ~1000 resultados
    if page >= 10:
        db.kv_set(f"vuelta:{topic}", vuelta + 1)              # nueva vuelta: otro orden, otros resultados
    log.info("Cola: +%d repos nuevos para '%s' (pág. %d, orden %s)", added, topic, page, orden)
    return added


# ----------------------------------------------------------------------------- un ciclo
def study_repo(cfg: Config, db: DB, gh: GitHubClient, log, cycle: int, repo) -> str:
    """Rol 'analista + experimentador + bibliotecario' para un repo. Devuelve una línea de resumen."""
    name = repo["full_name"]
    db.set_status(name, "working")  # checkpoint: si el proceso muere, recover() lo reencola
    dest = cfg.repos_dir / name.replace("/", "__")
    try:
        gh.fetch(repo, dest)
        analysis = analyze_repo(dest)
        analysis["herramientas"] = run_tools(cfg, dest, log)   # ruff, bandit, radon, vulture (las que estén instaladas)
        for tname, r in analysis["herramientas"].items():
            if "error" in r:
                continue
            if tname == "bandit" and r["alertas"].get("alta", 0):
                db.add_lesson(cycle, name, "seguridad_codigo", f"bandit encontró {r['alertas']['alta']} problema(s) de severidad alta: {r['resumen']}")
            if tname == "radon" and r["alertas"].get("max_complejidad", 0) >= 20:
                db.add_lesson(cycle, name, "complejidad", f"Función con complejidad ciclomática {r['alertas']['max_complejidad']}: difícil de probar y mantener.")
        if (cfg.simulate or cfg.execute_untrusted) and not sandbox_aislamiento(cfg):
            experiments = []
            log.warning(MENSAJE)
            db.add_lesson(cycle, name, "seguridad", "Ejecución omitida: no hay aislamiento verificado (Landlock o bubblewrap).")
        elif cfg.simulate or cfg.execute_untrusted:
            experiments = trial_and_error(cfg, db, log, cycle, name, dest)
        else:
            experiments = []
            db.add_lesson(cycle, name, "seguridad", "Ejecución omitida: activa --execute-untrusted dentro de una VM.")
        lessons = db.lessons_for(name, cycle)

        # Memoria: ¿qué recuerdo de repos anteriores que se parezca a este?
        query = " ".join(analysis["patrones"] + list(analysis["malas_practicas"]) + [l["category"] for l in lessons])
        related = recall(db, query, k=3, exclude_ref=name)
        try:
            contexto = extraer_contexto(dest)          # README, estructura y API del repo (datos ajenos)
        except Exception:
            contexto = {}
        note = write_repo_note(cfg, repo, analysis, experiments, lessons, related, contexto)
        db.index("nota", name, note)

        # Aprendizaje: recompensa para el tema que originó este repo + temas nuevos por curiosidad
        strong_ok = any(e["outcome"] == "ok" and STRENGTH.get(e["strategy"].split("+")[0], 0) >= 0.7
                        and "+llm" not in e["strategy"] for e in experiments)
        db.bump_topic(repo["topic"], reward=reward_for(analysis["calidad"], strong_ok))
        nuevos = derive_topics(cfg, db, analysis, local_module_names(dest))

        db.set_status(name, "done", analysis["calidad"])
        ok = sum(e["outcome"] == "ok" for e in experiments)
        extra = f"; temas nuevos por curiosidad: {', '.join(nuevos)}" if nuevos else ""
        return (f"Estudiado {name} (puntuación {repo['score']}, calidad {analysis['calidad']}); "
                f"experimentos: {len(experiments)}, exitosos: {ok}{extra}")
    except Exception as e:
        log.exception("Fallo con %s", name)
        db.set_status(name, "failed")
        db.add_lesson(cycle, name, "error_agente", f"{type(e).__name__}: {e}")
        return f"Fallo procesando {name}: {type(e).__name__}"
    finally:
        shutil.rmtree(dest, ignore_errors=True)  # libera disco: el conocimiento queda en Markdown/SQLite


def run_cycle(cfg: Config, db: DB, gh: GitHubClient, log, cycle: int) -> None:
    t0 = time.time()
    seed(cfg, db)
    rate = adapt(cfg, db)                       # ajusta la exploración según el rendimiento reciente
    actions = plan(cfg, db, cycle)              # el planificador decide qué hacer en este ciclo
    summary: list[str] = [f"Plan: {', '.join(actions)}" + (f" (éxito fuerte reciente {rate:.0%}, epsilon {cfg.epsilon})" if rate is not None else "")]
    topic = "-"

    if "explorar" in actions:
        topic = pick_topic(db)
        summary.append(f"Búsqueda en GitHub ('{topic}'): +{refill_queue(cfg, db, gh, topic, log)} repos candidatos")
    if "estudiar" in actions:
        repo = db.next_pending()
        if repo is None:
            summary.append("Cola vacía: nada que estudiar este ciclo")
        else:
            topic = repo["topic"]
            summary.append(study_repo(cfg, db, gh, log, cycle, repo))
    if "capacidades" in actions:
        summary += run_capabilities(cfg, db, cycle, log)
    if "resumen" in actions:
        write_playbook(cfg, db)
        summary.append("Manual aprendido (PLAYBOOK.md) actualizado")

    enforce_disk_budget(cfg, log)
    db.log_metrics(cycle, round(time.time() - t0, 2), db.cycle_sandbox_seconds(cycle),
                   round(dir_size_mb(cfg.base_dir), 2), db.done_count(), gh.api_calls)
    write_cycle(cfg, cycle, topic, summary)
    write_status(cfg, db)


# ----------------------------------------------------------------------------- diagnóstico
def doctor(cfg: Config) -> list[tuple[str, bool, str]]:
    """Como 'jarvis doctor': comprueba qué puede hacer este equipo y qué falta (todo gratuito)."""
    import sqlite3, urllib.request
    try:
        sqlite3.connect(":memory:").execute("CREATE VIRTUAL TABLE t USING fts5(x)")
        fts = True
    except sqlite3.OperationalError:
        fts = False

    def reachable(url: str) -> bool:
        try:
            urllib.request.urlopen(url, timeout=2)
            return True
        except Exception:
            return False

    return [
        ("Python >= 3.10", sys.version_info >= (3, 10), sys.version.split()[0]),
        ("git", bool(shutil.which("git")), "necesario para descargar repos"),
        ("SQLite FTS5 (memoria)", fts, "sin esto no hay búsqueda en la memoria"),
        ("GITHUB_TOKEN", bool(cfg.github_token), "opcional: sube el límite de 60 a 5000 peticiones/h"),
        ("pytest", importlib.util.find_spec("pytest") is not None, "opcional: más estrategias de prueba"),
        ("Pillow", importlib.util.find_spec("PIL") is not None, "etapa 2: imágenes (pip install pillow)"),
        ("ffmpeg", bool(shutil.which("ffmpeg")), "etapa 3: video (sudo apt install ffmpeg)"),
        ("aislamiento verificado", bool(sandbox_aislamiento(cfg)), "sin esto NO se ejecuta código ajeno (Landlock del kernel o bubblewrap)"),
        *[(f"plugin {t.name}", t.available(), t.what + ("" if t.available() else f" (pip install {t.name})")) for t in TOOLS],
        ("Ollama local", reachable("http://127.0.0.1:11434/api/tags"), "opcional: LLM gratis (ollama.com)"),
        ("Servidor LLM OpenAI-compatible", bool(cfg.llm_base_url) and reachable(cfg.llm_base_url.rstrip("/") + "/models"),
         "opcional: LLM_BASE_URL (llama.cpp, LM Studio...)"),
    ]


# ----------------------------------------------------------------------------- bucle infinito
def main() -> None:
    ap = argparse.ArgumentParser()
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--simulate", action="store_true", default=True)
    mode.add_argument("--real", action="store_true")
    ap.add_argument("--execute-untrusted", action="store_true")
    ap.add_argument("--install-deps", action="store_true", help="venv por repo con requirements.txt (solo wheels)")
    ap.add_argument("--cycles", type=int, default=None, help="Ciclos a ejecutar en esta sesión (omitir = infinito)")
    ap.add_argument("--home", type=Path, default=None)
    ap.add_argument("--ask", metavar="PREGUNTA", help="Pregunta a las notas del agente (solo responde con ellas, cita el repositorio) y sale")
    ap.add_argument("--bench", action="store_true", help="Informe: ¿mejora el agente con la experiencia? y sale")
    ap.add_argument("--doctor", action="store_true", help="Diagnóstico del entorno y sale")
    ap.add_argument("--sleep", type=float, default=None)
    ap.add_argument("--app", action="store_true", help="Abre el panel local (solo 127.0.0.1) y sale al cerrarlo")
    ap.add_argument("--escuela", type=int, metavar="N", help="Practica N ejercicios de programación y sale")
    ap.add_argument("--mantenimiento", action="store_true", help="Ejecuta una vez el ciclo de sueño (consolidar y olvidar) y sale")
    ap.add_argument("--bwrap", action="store_true", help="(obsoleto) el aislamiento se elige solo: Landlock, y bubblewrap si no hay Landlock")
    ap.add_argument("--sin-red", action="store_true", help="(por defecto) el código ajeno corre sin red")
    ap.add_argument("--con-red", action="store_true", help="Permite red al código ajeno (no recomendado)")
    ap.add_argument("--renovar-notas", type=int, nargs="?", const=5, metavar="N",
                    help="Reescribe N notas antiguas (por defecto 5, máximo 10) con el formato nuevo y sale; con --real y un modelo")
    ap.add_argument("--ping-modelo", action="store_true", help="UNA sola llamada al modelo configurado: comprueba clave, URL y modelo")
    ap.add_argument("--verificar-modelo", action="store_true", help="Comprueba si el modelo configurado sigue el protocolo JSON del asistente")
    ap.add_argument("--tarea", metavar="TEXTO", help="Modo asistente: cumple la tarea con herramientas y sale")
    a = ap.parse_args()

    if a.app:
        import app
        app.servir()
        return
    cfg = Config(simulate=not a.real, execute_untrusted=a.execute_untrusted, install_deps=a.install_deps, sin_red=not a.con_red,
                 use_bwrap=bool(a.bwrap))
    if a.home: cfg.base_dir = a.home.expanduser()
    if a.sleep is not None: cfg.cycle_sleep_s = a.sleep
    cfg.ensure_dirs()

    if a.doctor:
        for nombre, ok, nota in doctor(cfg):
            print(f"[{'OK' if ok else '--'}] {nombre}: {nota}")
        return
    if a.bench:
        print(bench_report(cfg, DB(cfg.db_path)))
        return
    if a.escuela:
        import escuela
        print(json.dumps(escuela.sesion(cfg, DB(cfg.db_path), a.escuela), ensure_ascii=False))
        return
    if a.ping_modelo:
        import llm
        from urllib.parse import urlparse
        destino = urlparse(cfg.llm_base_url).netloc if cfg.llm_base_url else ("Ollama local" if cfg.ollama_model else "ninguno")
        print(f"Proveedor: {destino} · modelo: {cfg.llm_model if cfg.llm_base_url else cfg.ollama_model} · clave configurada: {bool(cfg.llm_api_key)}")
        if not llm.available(cfg):
            print("[--] No hay modelo configurado (LLM_BASE_URL o OLLAMA_MODEL): el agente usará plantillas.")
            sys.exit(1)
        t0 = time.time()
        r = llm.chat(cfg, [{"role": "user", "content": "Responde solo con la palabra: listo"}], 300)
        print(f"[{'OK' if r else '--'}] {('respuesta: ' + r[:60]) if r else 'sin respuesta: ' + (llm.ultimo_error or 'desconocido')} ({time.time() - t0:.1f}s)")
        sys.exit(0 if r else 1)
    if a.verificar_modelo:
        import enrutador
        for nombre, ok, nota in enrutador.verificar_modelo(cfg):
            print(f"[{'OK' if ok else '--'}] {nombre}: {nota}")
        if cfg.llm_model_capaz or cfg.ollama_model_capaz:
            print("-- modelo capaz --")
            for nombre, ok, nota in enrutador.verificar_modelo(cfg, cfg.llm_model_capaz or cfg.ollama_model_capaz):
                print(f"[{'OK' if ok else '--'}] {nombre}: {nota}")
        return
    if a.tarea:
        import asistente
        db = DB(cfg.db_path)
        r = asistente.resolver(cfg, db, a.tarea)
        asistente.guardar(cfg, a.tarea, r)
        print(r["respuesta"])
        return
    if a.mantenimiento:
        import mantenimiento
        print(mantenimiento.resumen(mantenimiento.ejecutar(cfg, DB(cfg.db_path))))
        return
    if a.renovar_notas is not None:
        import llm
        import renovar
        logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                            handlers=[logging.StreamHandler(), logging.FileHandler(cfg.base_dir / "agente.log")])
        log = logging.getLogger("agente")
        print(renovar.resumen(renovar.renovar(cfg, DB(cfg.db_path), GitHubClient(cfg, log), log, a.renovar_notas)))
        log.info("%s", llm.resumen_uso())
        return
    if a.ask:
        print(responder_con_notas(cfg, DB(cfg.db_path), a.ask))   # solo con las notas, citando el repo; no ejecuta código
        return

    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                        handlers=[logging.StreamHandler(), logging.FileHandler(cfg.base_dir / "agente.log")])
    log = logging.getLogger("agente")
    db, gh = DB(cfg.db_path), GitHubClient(cfg, log)
    log.info("Reencolados tras reinicio: %d", db.recover())

    stop = {"flag": False}
    for sig in (signal.SIGINT, signal.SIGTERM):
        signal.signal(sig, lambda *_: stop.update(flag=True))

    done = 0
    while not stop["flag"] and (a.cycles is None or done < a.cycles):
        cycle = int(db.kv_get("cycle", 0)) + 1
        log.info("=== Ciclo %d (modo %s) ===", cycle, "simulación" if cfg.simulate else "real")
        try:
            run_cycle(cfg, db, gh, log, cycle)
        except Exception:
            log.exception("Error inesperado en el ciclo; el agente continúa")
        db.kv_set("cycle", cycle)  # checkpoint al final de cada ciclo
        import llm
        log.info("%s", llm.resumen_uso())          # deja constancia de si se usó el modelo o las plantillas
        done += 1
        if cfg.mantenimiento_cada and cycle % cfg.mantenimiento_cada == 0:
            try:
                import mantenimiento
                log.info(mantenimiento.resumen(mantenimiento.ejecutar(cfg, db)))
            except Exception:
                log.exception("Falló el mantenimiento; continúa")
        if cfg.escuela_cada and cycle % cfg.escuela_cada == 0 and not cfg.simulate:
            try:
                import escuela
                from llm import available
                if available(cfg):
                    log.info("Escuela: %s", escuela.sesion(cfg, db, 2, log))
            except Exception:
                log.exception("Falló la sesión de Escuela; continúa")
        if (cfg.base_dir / "PAUSA").exists():           # `touch PAUSA` pausa el aprendizaje sin detener el servicio
            log.info("Pausado (existe el archivo PAUSA)")
            while (cfg.base_dir / "PAUSA").exists() and not stop["flag"]:
                time.sleep(1)
        for _ in range(int(cfg.cycle_sleep_s * 10)):  # espera interrumpible
            if stop["flag"]: break
            time.sleep(0.1)
    import llm
    log.info("%s", llm.resumen_uso())
    log.info("Agente detenido limpiamente en el ciclo %s", db.kv_get("cycle"))


if __name__ == "__main__":
    main()
