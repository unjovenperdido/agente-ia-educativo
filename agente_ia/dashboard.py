"""Genera STATUS.md: panel de estado legible en GitHub o en cualquier editor."""
from __future__ import annotations

from datetime import datetime, timezone

from config import Config
from db import DB


def write_status(cfg: Config, db: DB) -> None:
    q = lambda sql: db.conn.execute(sql).fetchall()
    status = {r["status"]: r["n"] for r in q("SELECT status, COUNT(*) n FROM repos GROUP BY status")}
    L = [f"# Estado del agente\n",
         f"Actualizado: {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC · Ciclo actual: {db.kv_get('cycle', 0)}\n",
         "## Repositorios", *[f"- {k}: {v}" for k, v in sorted(status.items())], "",
         "## Estrategias de prueba (éxitos / intentos)"]
    for r in q("SELECT strategy, SUM(outcome='ok') ok, COUNT(*) n FROM experiments GROUP BY strategy ORDER BY n DESC"):
        L.append(f"- `{r['strategy']}`: {r['ok'] or 0} / {r['n']}")
    L += ["", "## Lecciones por categoría"]
    L += [f"- {c}: {n}" for c, n in db.lesson_counts()] or ["- (aún ninguna)"]
    L += ["", "## Últimos repos estudiados"]
    for r in q("SELECT full_name, score, quality FROM repos WHERE status='done' ORDER BY done_ts DESC LIMIT 5"):
        L.append(f"- {r['full_name']} (puntuación {r['score']}, calidad {r['quality']})")
    (cfg.base_dir / "STATUS.md").write_text("\n".join(L) + "\n")
