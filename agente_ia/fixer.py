"""Arreglos propuestos por un LLM local, VERIFICADOS en el sandbox antes de aceptarse.

Flujo: una prueba fuerte falla -> el modelo propone UN cambio mínimo (buscar/reemplazar) en UN archivo
de código -> se valida el parche -> se aplica a la copia temporal -> se repiten las pruebas. Solo si
pasan, el arreglo cuenta como lección verificada y alimenta al modelo como ejemplo en el futuro.

Contra el "reward hacking" (arreglar haciendo trampa), un parche se rechaza si:
  - toca un archivo de pruebas, conftest o algo fuera del repo;
  - no es un único reemplazo exacto o es demasiado grande;
  - introduce formas de saltarse las pruebas (skip, xfail, sys.exit, os._exit...).
"""
from __future__ import annotations

import json
import re
import time
from pathlib import Path

from config import Config
from db import DB
from llm import available, complete
from memory import recall
from sandbox import RunResult, run as sandbox_run

TB_FILE = re.compile(r'File "([^"]+)", line (\d+)')
IS_TEST = re.compile(r"(^|/)(tests?|testing)(/|$)|(^|/)(test_[^/]*|[^/]*_test|conftest)\.py$")
CHEATS = re.compile(r"skip|xfail|sys\.exit|os\._exit|exit\(|pytest\.mark|unittest\.skip|__import__\(['\"]os", re.I)
MAX_PATCH = 2000
STATE = {"spent": 0.0}   # segundos gastados en el modelo en esta ejecución (presupuesto)
MAX_CONTEXT = 6000


def is_test_path(rel: str) -> bool:
    return bool(IS_TEST.search(rel.replace("\\", "/")))


def _inside(root: Path, p: Path) -> str | None:
    try:
        return p.resolve().relative_to(root.resolve()).as_posix()
    except (ValueError, OSError):
        return None


def candidate_files(root: Path, output: str, max_files: int = 2) -> list[str]:
    """Archivos de código (nunca de pruebas) relacionados con el fallo: los del traceback y los que las pruebas importan."""
    found: list[str] = []
    tests: list[Path] = []

    def add(p: Path):
        rel = _inside(root, p)
        if rel and p.is_file() and p.suffix == ".py" and not is_test_path(rel) and rel not in found:
            found.append(rel)

    for fpath, _ in TB_FILE.findall(output):
        p = Path(fpath) if Path(fpath).is_absolute() else root / fpath
        rel = _inside(root, p)
        if rel is None:
            continue
        (tests.append(p) if is_test_path(rel) else add(p))
    for t in tests:
        if t.is_file():
            for m in re.finditer(r"^\s*(?:from|import)\s+([\w\.]+)", t.read_text(errors="ignore"), re.M):
                mod = m.group(1).replace(".", "/")
                add(root / f"{mod}.py")
                add(root / mod / "__init__.py")
    return found[:max_files]


def error_signature(res: RunResult) -> str:
    """Línea más informativa del fallo (p. ej. 'AssertionError: 6 != 5'), no el resumen ('FAILED (failures=1)')."""
    lines = [l.strip() for l in (res.stderr + "\n" + res.stdout).splitlines() if l.strip()]
    for pat in (r"^[\w\.]*(Error|Exception)\b", r"assert", r"FAIL"):   # de más a menos informativa
        hits = [l for l in lines if re.search(pat, l)]
        if hits:
            return hits[-1][:200]
    return (lines[-1] if lines else "fallo sin mensaje")[:200]


def build_prompt(db: DB, root: Path, res: RunResult) -> str | None:
    files = candidate_files(root, res.stderr + "\n" + res.stdout)
    if not files:
        return None
    ctx, used = [], 0
    for rel in files:
        text = (root / rel).read_text(errors="ignore")[: MAX_CONTEXT // len(files)]
        ctx.append(f"=== {rel} ===\n{text}")
        used += len(text)
    ejemplos = recall(db, error_signature(res), k=2, kind="arreglo")  # arreglos verificados parecidos (few-shot propio)
    ej = "\n".join(f"- {h['snippet']}" for h in ejemplos)
    return ("Eres un ingeniero de Python. Una prueba falla. Propón UN cambio mínimo en UN archivo de código "
            "(nunca en archivos de pruebas).\n"
            'Responde SOLO con JSON: {"file": "ruta/relativa.py", "old": "texto exacto a reemplazar", '
            '"new": "texto nuevo", "why": "explicación breve en español"}\n'
            'Reglas: "old" debe aparecer exactamente una vez en el archivo; no desactives, saltes ni borres '
            "pruebas o comprobaciones.\n"
            + (f"Arreglos verificados anteriormente que se parecen:\n{ej}\n" if ej else "")
            + f"\nSalida del fallo:\n{(res.stderr + res.stdout)[-1500:]}\n\nCódigo:\n" + "\n".join(ctx))


def parse_patch(text: str) -> dict | None:
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        return None
    try:
        d = json.loads(m.group(0))
    except json.JSONDecodeError:
        return None
    return d if isinstance(d, dict) else None


def validate_patch(root: Path, patch: dict) -> tuple[bool, str]:
    """(ok, motivo). Es la barrera de seguridad: ningún parche llega al sandbox sin pasar por aquí."""
    f, old, new = patch.get("file"), patch.get("old"), patch.get("new")
    if not all(isinstance(x, str) for x in (f, old, new)) or not old:
        return False, "formato inválido"
    if len(old) > MAX_PATCH or len(new) > MAX_PATCH:
        return False, "parche demasiado grande"
    path = root / f
    rel = _inside(root, path)
    if rel is None:
        return False, "ruta fuera del repositorio"
    if is_test_path(rel):
        return False, "intenta modificar pruebas"
    if path.suffix != ".py" or not path.is_file():
        return False, "archivo inexistente o no es .py"
    if old == new:
        return False, "no cambia nada"
    if CHEATS.search(new) and not CHEATS.search(old):
        return False, "introduce una forma de saltarse las pruebas"
    if path.read_text(errors="ignore").count(old) != 1:
        return False, "'old' no aparece exactamente una vez"
    return True, "ok"


def try_llm_fix(cfg: Config, db: DB, log, cycle: int, name: str, root: Path, cmd: list[str],
                res: RunResult, strat: str, extra_pp: list[Path]) -> tuple[RunResult, str] | None:
    """Intenta arreglar un fallo. Devuelve (resultado, 'ok'|'fail') si llegó a aplicar un parche; None si no hubo parche válido."""
    if not (cfg.llm_fix and available(cfg)):
        return None
    if STATE["spent"] >= cfg.llm_budget_s:
        db.log_trace(cycle, name, "arreglo_llm", {"resultado": "presupuesto de tiempo agotado"})
        return None
    prompt = build_prompt(db, root, res)
    if prompt is None:
        db.log_trace(cycle, name, "arreglo_llm", {"resultado": "sin archivos candidatos"})
        return None
    t0 = time.time()
    raw = complete(cfg, prompt, max_tokens=500)
    STATE["spent"] += time.time() - t0
    patch = parse_patch(raw) if raw else None
    if patch is None:
        db.log_trace(cycle, name, "arreglo_llm", {"resultado": "sin respuesta válida del modelo"})
        return None
    ok, why_not = validate_patch(root, patch)
    if not ok:
        db.log_trace(cycle, name, "arreglo_llm", {"resultado": "rechazado", "motivo": why_not, "archivo": str(patch.get("file"))})
        db.add_lesson(cycle, name, "arreglo_rechazado", f"El modelo propuso un parche no válido: {why_not}.")
        return None

    path = root / patch["file"]
    original = path.read_text(errors="ignore")
    path.write_text(original.replace(patch["old"], patch["new"], 1))
    new_res = sandbox_run(cmd, root, cfg, extra_pp)
    passed = new_res.returncode == 0 and not new_res.timed_out
    db.log_experiment(cycle, name, strat + "+llm", " ".join(cmd[:4]), new_res, "ok" if passed else "fail")
    if not passed:
        path.write_text(original)       # reversión: un parche que no arregla nada no se queda
        db.log_trace(cycle, name, "arreglo_llm", {"resultado": "no arregló", "archivo": patch["file"]})
        db.add_lesson(cycle, name, "arreglo_fallido", f"El parche del modelo en {patch['file']} no hizo pasar las pruebas y se revirtió.")
        return new_res, "fail"

    sig, razon = error_signature(res), str(patch.get("why", ""))[:200]
    resumen = f"{sig} -> {razon} ({patch['old'][:80]!r} => {patch['new'][:80]!r})"
    db.index("arreglo", name, resumen)
    db.add_lesson(cycle, name, "arreglo_llm", f"Arreglo verificado en {patch['file']}: {razon}")
    db.log_trace(cycle, name, "arreglo_llm", {"resultado": "ok", "archivo": patch["file"]})
    log.info("Arreglo verificado por el modelo en %s (%s)", name, patch["file"])
    return new_res, "ok"
