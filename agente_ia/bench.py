"""`--bench`: informe de rendimiento del propio agente (equivalente sencillo a `jarvis bench`).

Responde a la pregunta clave: ¿está mejorando con la experiencia? Compara la primera mitad de los
repos estudiados con la segunda en intentos por repo, tiempo de sandbox y éxito de pruebas fuertes.
"""
from __future__ import annotations

from config import STRENGTH, Config
from db import DB


def _half_stats(db: DB, repos: list[str]) -> dict:
    if not repos:
        return {"repos": 0, "intentos": 0.0, "sandbox_s": 0.0, "exito_fuerte": None}
    marks = ",".join("?" * len(repos))
    rows = db.conn.execute(
        f"SELECT repo, strategy, outcome, duration FROM experiments WHERE repo IN ({marks})", repos).fetchall()
    strong = [r for r in rows if STRENGTH.get(r["strategy"].split("+")[0], 0) >= 0.7]
    return {"repos": len(repos), "intentos": len(rows) / len(repos),
            "sandbox_s": sum(r["duration"] for r in rows) / len(repos),
            "exito_fuerte": (sum(r["outcome"] == "ok" for r in strong) / len(strong)) if strong else None}


def report(cfg: Config, db: DB) -> str:
    done = [r["full_name"] for r in db.conn.execute(
        "SELECT full_name FROM repos WHERE status='done' ORDER BY done_ts").fetchall()]
    L = [f"# Bench del agente · {len(done)} repos estudiados", ""]
    if len(done) < 6:
        return "\n".join(L + ["Aún hay pocos repos para comparar (mínimo 6). Deja correr más ciclos."])

    mid = len(done) // 2
    a, b = _half_stats(db, done[:mid]), _half_stats(db, done[mid:])
    fmt = lambda v: "n/d" if v is None else f"{v:.0%}"
    L += ["## ¿Mejora con la experiencia?", "",
          "| | Primera mitad | Segunda mitad |", "|---|---|---|",
          f"| Repos | {a['repos']} | {b['repos']} |",
          f"| Experimentos por repo | {a['intentos']:.2f} | {b['intentos']:.2f} |",
          f"| Segundos de sandbox por repo | {a['sandbox_s']:.2f} | {b['sandbox_s']:.2f} |",
          f"| Éxito en pruebas fuertes | {fmt(a['exito_fuerte'])} | {fmt(b['exito_fuerte'])} |", ""]

    L += ["## Estrategias", "", "| Estrategia | Éxitos/intentos | Segundos medios |", "|---|---|---|"]
    for r in db.conn.execute("SELECT strategy, SUM(outcome='ok') ok, COUNT(*) n, AVG(duration) d "
                             "FROM experiments GROUP BY strategy ORDER BY n DESC").fetchall():
        L.append(f"| `{r['strategy']}` | {r['ok'] or 0}/{r['n']} | {r['d']:.2f} |")

    # Efecto directo de las habilidades: más fiable que la comparación global, que depende de qué repos toquen
    applied = {r["repo"] for r in db.conn.execute("SELECT repo FROM traces WHERE kind='skill_aplicada'")}
    fixed = {r["repo"] for r in db.conn.execute(
        "SELECT DISTINCT repo FROM experiments WHERE strategy LIKE '%+stub'")} - applied
    count = lambda repo: db.conn.execute("SELECT COUNT(*) c FROM experiments WHERE repo=?", (repo,)).fetchone()["c"]
    mean = lambda repos: (sum(count(r) for r in repos) / len(repos)) if repos else None
    show = lambda v: "n/d" if v is None else f"{v:.2f}"
    L += ["", "## Efecto directo de las habilidades", "",
          f"- Repos con habilidad aplicada de antemano: {len(applied)} · experimentos por repo: {show(mean(applied))}",
          f"- Repos que tuvieron que corregirse a mano (sin habilidad): {len(fixed)} · experimentos por repo: {show(mean(fixed))}"]

    skills = db.skill_rows()
    L += ["", "## Habilidades aprendidas", ""]
    L += [f"- `{s['name']}`: {s['wins']} éxitos en {s['uses']} usos "
          f"({ {1: 'promovida', 0: 'en observación', -1: 'retirada'}[s['promoted']] })" for s in skills] or ["- Ninguna todavía."]
    n_tr = db.conn.execute("SELECT COUNT(*) c FROM traces").fetchone()["c"]
    L += ["", f"Trazas de decisión registradas: {n_tr}"]
    return "\n".join(L)
