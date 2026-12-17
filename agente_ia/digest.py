"""PLAYBOOK.md: el manual que el agente destila de su propia experiencia (equivalente a 'skills' aprendidas)."""
from __future__ import annotations

from datetime import datetime, timezone

from config import STRENGTH, Config
from db import DB
from llm import explain


def write_playbook(cfg: Config, db: DB) -> None:
    q = lambda sql, *a: db.conn.execute(sql, a).fetchall()
    L = ["# Manual aprendido por el agente", "",
         f"Generado: {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC · Ciclo {db.kv_get('cycle', 0)} · "
         f"Repos estudiados: {db.done_count()}", ""]

    L += ["## Reglas que se repiten (errores y correcciones)"]
    rules = q("SELECT category, COUNT(*) n, MIN(text) ejemplo FROM lessons "
              "WHERE category NOT IN ('exito','capacidad') GROUP BY category HAVING n >= 2 ORDER BY n DESC LIMIT 10")
    L += [f"- **{r['category']}** ({r['n']} veces): {r['ejemplo']}" for r in rules] or ["- Aún no hay patrones repetidos."]

    L += ["", "## Estrategias de prueba (éxitos/intentos, ponderadas por fuerza)"]
    for r in q("SELECT strategy, SUM(outcome='ok') ok, COUNT(*) n FROM experiments GROUP BY strategy ORDER BY n DESC"):
        peso = STRENGTH.get(r["strategy"].split("+")[0], 0)
        L.append(f"- `{r['strategy']}`: {r['ok'] or 0}/{r['n']} (fuerza {peso})")

    L += ["", "## Temas más productivos"]
    for r in q("SELECT name, pulls, reward, origin FROM topics WHERE pulls > 0 "
               "ORDER BY reward * 1.0 / pulls DESC LIMIT 8"):
        L.append(f"- {r['name']} ({r['origin']}): rendimiento {r['reward'] / r['pulls']:.2f} por búsqueda ({r['pulls']} búsquedas)")

    best = q("SELECT full_name, quality FROM repos WHERE status='done' ORDER BY quality DESC LIMIT 5")
    L += ["", "## Repos con mejor calidad medida"] + [f"- {r['full_name']}: {r['quality']}/100" for r in best]

    base = "\n".join(L)
    resumen = explain(cfg, "Resume en 4 frases, en español claro, qué ha aprendido este agente:\n" + base,
                      "Resumen automático: el agente prioriza estrategias con pruebas reales, "
                      "repite las que mejor funcionan y explora temas nuevos según su rendimiento.")
    (cfg.base_dir / "PLAYBOOK.md").write_text(L[0] + "\n\n" + resumen + "\n\n" + "\n".join(L[2:]) + "\n")
