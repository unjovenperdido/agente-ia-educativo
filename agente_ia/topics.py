"""Selección de temas como un bandido UCB1 + curiosidad.

- Elige el tema que mejor rinde (calidad de repos estudiados y pruebas fuertes superadas),
  sin dejar de explorar temas poco probados.
- Descubre temas nuevos a partir de las librerías de los repos de buena calidad que estudia.
"""
from __future__ import annotations

import math
import sys

from config import Config
from db import DB


def seed(cfg: Config, db: DB) -> None:
    for t in cfg.topics:
        db.add_topic(t, "semilla")


def pick_topic(db: DB) -> str:
    rows = db.topic_rows()
    fresh = [r for r in rows if r["pulls"] == 0]
    if fresh:                                   # primero se prueba todo tema nuevo
        choice = fresh[0]["name"]
    else:
        total = sum(r["pulls"] for r in rows)
        choice = max(rows, key=lambda r: r["reward"] / r["pulls"]
                     + math.sqrt(2 * math.log(total) / r["pulls"]))["name"]
    db.bump_topic(choice, pulls=1)
    return choice


def reward_for(quality: float, strong_ok: bool) -> float:
    """Recompensa 0-1: 60 % calidad medida del repo, 40 % si pasó una prueba fuerte."""
    return round(0.6 * quality / 100 + 0.4 * (1.0 if strong_ok else 0.0), 3)


def derive_topics(cfg: Config, db: DB, analysis: dict, local_names: set[str]) -> list[str]:
    """Curiosidad: un repo de buena calidad que usa la librería X sugiere el tema 'python X'."""
    if analysis["calidad"] < 60:
        return []
    new = []
    for mod, _ in analysis["top_imports"]:
        if db.topic_count() >= cfg.max_topics:
            break
        if mod in sys.stdlib_module_names or mod in local_names or len(mod) < 3:
            continue
        if db.add_topic(f"python {mod}", "curiosidad"):
            new.append(f"python {mod}")
    return new
