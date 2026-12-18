"""Habilidades aprendidas: arreglos que funcionaron varias veces se promueven y se reutilizan.

Equivale a las "skills" de OpenJarvis (formato SKILL.md al estilo agentskills.io), pero se generan
solas a partir de la experiencia del agente. Hoy hay un tipo: 'stub' (módulo faltante que se
sustituye por un stub para poder ejecutar las pruebas). Cada habilidad guarda su tasa de éxito.
"""
from __future__ import annotations

import re
import shutil
from pathlib import Path

from config import Config
from db import DB


def slug(name: str) -> str:
    """Nombre válido según el estándar Agent Skills (agentskills.io): a-z, 0-9 y guiones, máx. 64,
    sin guiones al inicio/fin ni consecutivos. Debe coincidir con el nombre de la carpeta."""
    s = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return (s[:64].strip("-")) or "skill"


def _skill_md(name: str, mod: str, wins: int) -> str:
    n = slug(name)
    return (f"---\nname: {n}\n"
            f"description: Cuando un repo importa el módulo '{mod}' y no está instalado, crear un stub vacío "
            f"antes de ejecutar las pruebas. Úsala al ver ModuleNotFoundError por '{mod}'.\n"
            f"license: Apache-2.0\n"
            f"compatibility: Python 3.10+; pensada para el sandbox del agente educativo.\n"
            f"metadata:\n  origen: aprendida-automaticamente\n  exitos: \"{wins}\"\n---\n\n"
            f"# {n}\n\nAprendida automáticamente tras {wins} éxitos.\n\n"
            f"1. Buscar `import {mod}` o `from {mod} import ...` en el código del repo.\n"
            f"2. Crear `{mod}.py` vacío en la carpeta de stubs del sandbox.\n"
            f"3. Ejecutar las pruebas; si pasan, la habilidad suma un éxito.\n\n"
            f"Límite: un stub solo permite importar; no valida el comportamiento real de '{mod}'.\n")


def record_stub_win(cfg: Config, db: DB, mod: str, log) -> None:
    name = f"stub-{mod}"
    if db.skill_win(name, "stub", mod):
        path = cfg.base_dir / "skills" / slug(name) / "SKILL.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        wins = next(r["wins"] for r in db.skill_rows() if r["name"] == name)
        path.write_text(_skill_md(name, mod, wins))
        log.info("Habilidad nueva promovida: %s", name)


def _repo_imports(root: Path, mod: str) -> bool:
    pat = re.compile(rf"^\s*(import|from)\s+{re.escape(mod)}\b", re.M)
    for p in list(root.rglob("*.py"))[:300]:
        try:
            if pat.search(p.read_text(errors="ignore")):
                return True
        except OSError:
            continue
    return False


def apply_skills(db: DB, root: Path, stubs: Path, cycle: int, repo: str) -> list[str]:
    """Aplica de antemano las habilidades que corresponden a este repo. Devuelve sus nombres."""
    applied = []
    for s in db.promoted_skills("stub"):
        if _repo_imports(root, s["arg"]):
            (stubs / f"{s['arg']}.py").write_text("# stub (habilidad aprendida)\n")
            applied.append(s["name"])
            db.log_trace(cycle, repo, "skill_aplicada", {"skill": s["name"]})
    return applied


def retire_skill_file(cfg: Config, name: str, log) -> None:
    """Mantenimiento del banco de habilidades: una habilidad que falla demasiado se retira."""
    shutil.rmtree(cfg.base_dir / "skills" / slug(name), ignore_errors=True)
    log.warning("Habilidad retirada por bajo rendimiento: %s", name)
