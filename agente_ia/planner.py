"""Planificador: decide qué hacer en cada ciclo y adapta su propia exploración (rol 'orquestador')."""
from __future__ import annotations

from config import Config
from db import DB


def adapt(cfg: Config, db: DB):
    """Si las pruebas fuertes fallan mucho, explora más estrategias; si van bien, explota lo que funciona."""
    rate = db.strong_success_rate()
    if rate is not None:
        cfg.epsilon = round(min(0.4, max(0.1, 0.1 + 0.3 * (1 - rate))), 2)
    return rate


def plan(cfg: Config, db: DB, cycle: int) -> list[str]:
    actions = []
    if db.pending_count() < cfg.queue_low_water:
        actions.append("explorar")      # buscar repos nuevos en el tema elegido
    actions.append("estudiar")          # analizar + probar el mejor repo pendiente
    if cycle % cfg.capability_every == 0:
        actions.append("capacidades")   # imágenes / video si están desbloqueadas
    if cycle % cfg.digest_every == 0:
        actions.append("resumen")       # reescribir el manual aprendido (PLAYBOOK.md)
    return actions
