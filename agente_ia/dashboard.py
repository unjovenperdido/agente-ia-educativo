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
    m = q("SELECT COUNT(*) n, AVG(seconds) s, AVG(sandbox_seconds) sb, MAX(disk_mb) d, MAX(api_calls) a FROM metrics")[0]
    if m["n"]:
        L += ["", "## Eficiencia",
              f"- Tiempo medio por ciclo: {m['s']:.1f}s (sandbox: {m['sb']:.1f}s)",
              f"- Disco usado (máx.): {m['d']:.1f} MB · Peticiones a GitHub (sesión máx.): {m['a']}",
              f"- Exploración actual (epsilon): {cfg.epsilon}"]
    L += ["", "## Temas (búsquedas · rendimiento por búsqueda)"]
    for r in q("SELECT name, pulls, reward, origin FROM topics ORDER BY reward * 1.0 / MAX(pulls,1) DESC LIMIT 8"):
        L.append(f"- {r['name']} ({r['origin']}): {r['pulls']} búsquedas · {r['reward'] / max(r['pulls'], 1):.2f}")
    sk = db.skill_rows()
    if sk:
        L += ["", "## Habilidades aprendidas"] + [
            f"- {s['name']}: {s['wins']} éxitos / {s['uses']} usos ({'promovida' if s['promoted'] else 'en observación'})"
            for s in sk[:8]]
    L += ["", "## Últimos repos estudiados"]
    for r in q("SELECT full_name, score, quality FROM repos WHERE status='done' ORDER BY done_ts DESC LIMIT 5"):
        L.append(f"- {r['full_name']} (puntuación {r['score']}, calidad {r['quality']})")
    (cfg.base_dir / "STATUS.md").write_text("\n".join(L) + "\n")
