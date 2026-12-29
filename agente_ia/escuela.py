"""Escuela de programación: el agente practica con ejercicios, recibe solo el resultado de pruebas ocultas,
corrige y aprende. Cada ejercicio resuelto se guarda como ejemplo reutilizable (memoria FTS5) y los errores
se convierten en lecciones. Los niveles se desbloquean con >= 80 % de aciertos en el anterior.
Sin modelo configurado no hace nada (la escuela necesita un LLM que escriba el código)."""
from __future__ import annotations

import json
import re
import shutil
import tempfile
from pathlib import Path

from config import Config
from curriculo import EJERCICIOS
from db import DB
from llm import available, chat
from memory import recall
from aislamiento import MENSAJE
from sandbox import aislamiento, run as sandbox_run

INTENTOS = 3
MAX_SESIONES = 3              # veces que se reintenta un ejercicio no resuelto (entre ejecuciones)
UMBRAL_NIVEL = 0.8
TRAMPAS = re.compile(r"sys\.exit|os\._exit|\bexit\(|\bquit\(|import\s+unittest|unittest\.|test_ej|__import__|"
                     r"subprocess|\bopen\(|importlib")
FENCE = re.compile(r"```(?:python|py)?\s*\n(.*?)```", re.S)


def progreso(db: DB) -> dict:
    return json.loads(db.kv_get("escuela", "{}") or "{}")


def guardar_progreso(db: DB, p: dict) -> None:
    db.kv_set("escuela", json.dumps(p))


def nivel_desbloqueado(p: dict) -> int:
    n = 1
    while True:
        del_nivel = [e for e in EJERCICIOS if e["nivel"] == n]
        if not del_nivel or n >= max(e["nivel"] for e in EJERCICIOS):
            return n
        if sum(1 for e in del_nivel if p.get(e["id"], {}).get("resuelto")) / len(del_nivel) < UMBRAL_NIVEL:
            return n
        n += 1


def siguiente(p: dict) -> dict | None:
    """Primer ejercicio sin resolver (y no agotado) del nivel actual; si no hay, de niveles ya desbloqueados."""
    tope = nivel_desbloqueado(p)
    for e in EJERCICIOS:
        est = p.get(e["id"], {})
        if e["nivel"] <= tope and not est.get("resuelto") and est.get("sesiones", 0) < MAX_SESIONES:
            return e
    return None


def extraer_codigo(texto: str) -> str:
    m = FENCE.findall(texto)
    return (max(m, key=len) if m else texto).strip()


def validar(codigo: str, firma: str) -> str | None:
    """None si es aceptable; si no, el motivo. Las pruebas corren en la sandbox, esto frena trampas obvias."""
    if not codigo or len(codigo) > 6000:
        return "código vacío o demasiado largo"
    if TRAMPAS.search(codigo):
        return "usa construcciones no permitidas (salir del programa, tocar las pruebas, abrir archivos...)"
    if not re.search(rf"^\s*(def|class)\s+{re.escape(firma)}\b", codigo, re.M):
        return f"no define `{firma}`"
    return None


def prompt_intento(e: dict, ejemplos: list[str], previo: tuple[str, str] | None) -> list[dict]:
    sis = ("Eres un programador Python cuidadoso. Responde SOLO con un bloque ```python con el código completo "
           "de solucion.py (solo librería estándar, sin print ni código de prueba).")
    usr = f"Ejercicio: {e['titulo']}\n{e['enunciado']}\n"
    if ejemplos:
        usr += "\nEjemplos resueltos antes por ti (para inspirarte, no los copies):\n" + "\n---\n".join(ejemplos[:2]) + "\n"
    if previo:
        usr += (f"\nTu intento anterior:\n```python\n{previo[0]}\n```\nResultado de las pruebas (ocultas):\n{previo[1]}\n"
                "Corrige el error de fondo, no solo el síntoma.")
    return [{"role": "system", "content": sis}, {"role": "user", "content": usr}]


def resumen_error(res) -> str:
    if res.timed_out:
        return "TIEMPO AGOTADO: tu solución es demasiado lenta o entra en un bucle infinito."
    txt = (res.stderr + res.stdout).strip().splitlines()
    clave = [l for l in txt if re.match(r"\s*(AssertionError|\w*Error|\w*Exception|FAIL:|ERROR:)", l)]
    return "\n".join((clave or txt)[-8:])[:900]


def probar(cfg: Config, e: dict, codigo: str):
    work = Path(tempfile.mkdtemp(dir=cfg.sandbox_dir))
    try:
        (work / "solucion.py").write_text(codigo)
        (work / "test_ej.py").write_text(e["tests"])
        return sandbox_run(["python3", "-m", "unittest", "-q", "test_ej"], work, cfg)
    finally:
        shutil.rmtree(work, ignore_errors=True)


def practicar(cfg: Config, db: DB, e: dict, log=None, cycle: int = 0) -> bool:
    """Un ejercicio con hasta INTENTOS intentos. Devuelve True si pasó todas las pruebas."""
    ejemplos = [h["snippet"] for h in recall(db, e["titulo"] + " " + e["enunciado"], 2, kind="ejercicio")]
    previo: tuple[str, str] | None = None
    for n in range(1, INTENTOS + 1):
        texto = chat(cfg, prompt_intento(e, ejemplos, previo), max_tokens=900)
        if texto is None:
            return False
        codigo = extraer_codigo(texto)
        motivo = validar(codigo, e["firma"])
        if motivo:
            previo = (codigo[:1500], f"Rechazado antes de probar: {motivo}")
            db.log_trace(cycle, "escuela/" + e["id"], "rechazado", {"intento": n, "motivo": motivo})
            continue
        res = probar(cfg, e, codigo)
        ok = res.returncode == 0 and not res.timed_out
        db.log_trace(cycle, "escuela/" + e["id"], "intento", {"n": n, "ok": ok, "s": round(res.duration, 2)})
        if ok:
            db.add_lesson(cycle, "escuela/" + e["id"], "ejercicio_ok",
                          f"'{e['titulo']}' resuelto en el intento {n} de {INTENTOS}.")
            db.index("ejercicio", "escuela/" + e["id"], f"{e['titulo']}. {e['enunciado']}\n{codigo}")
            if previo:   # lo más valioso: qué error se corrigió
                db.add_lesson(cycle, "escuela/" + e["id"], "arreglo_aprendido",
                              f"En '{e['titulo']}' el error «{previo[1].splitlines()[-1][:150]}» se corrigió cambiando el enfoque.")
            return True
        previo = (codigo, resumen_error(res))
        db.add_lesson(cycle, "escuela/" + e["id"], "ejercicio_fallo",
                      f"'{e['titulo']}' intento {n}: {previo[1].splitlines()[-1][:200] if previo[1] else 'fallo'}")
    return False


def sesion(cfg: Config, db: DB, max_ejercicios: int = 5, log=None) -> dict:
    """Practica hasta max_ejercicios ejercicios pendientes. Devuelve un resumen y escribe ESCUELA.md."""
    if not available(cfg):
        return {"error": "No hay modelo configurado (OLLAMA_MODEL o LLM_BASE_URL)."}
    if not aislamiento(cfg):
        return {"error": MENSAJE}
    p = progreso(db)
    hechos = []
    for _ in range(max_ejercicios):
        e = siguiente(p)
        if not e:
            break
        ok = practicar(cfg, db, e, log, cycle=int(db.kv_get("cycle", 0)))
        est = p.setdefault(e["id"], {"intentos": 0, "sesiones": 0, "resuelto": False})
        est["sesiones"] += 1
        est["resuelto"] = est["resuelto"] or ok
        guardar_progreso(db, p)
        hechos.append((e["id"], ok))
        if log:
            log.info("[escuela] %s -> %s", e["id"], "OK" if ok else "falló")
    informe(cfg, p)
    return {"practicados": hechos, "nivel": nivel_desbloqueado(p),
            "resueltos": sum(1 for v in p.values() if v.get("resuelto")), "total": len(EJERCICIOS)}


def informe(cfg: Config, p: dict) -> Path:
    lineas = ["# Escuela de programación", "",
              f"Nivel desbloqueado: {nivel_desbloqueado(p)} · resueltos: "
              f"{sum(1 for v in p.values() if v.get('resuelto'))}/{len(EJERCICIOS)}", ""]
    for e in EJERCICIOS:
        est = p.get(e["id"], {})
        marca = "✅" if est.get("resuelto") else ("⛔ agotado" if est.get("sesiones", 0) >= MAX_SESIONES else "⬜")
        lineas.append(f"- N{e['nivel']} {e['titulo']}: {marca} (sesiones: {est.get('sesiones', 0)})")
    cfg.knowledge_dir.mkdir(parents=True, exist_ok=True)
    out = cfg.knowledge_dir / "ESCUELA.md"
    out.write_text("\n".join(lineas) + "\n")
    return out
