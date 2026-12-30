"""Registro didáctico en Markdown: una nota por repo y un resumen por ciclo."""
from __future__ import annotations

from datetime import datetime

from config import Config
import llm
from llm import explain


def write_repo_note(cfg: Config, repo, analysis: dict, experiments: list[dict], lessons,
                    related: list[dict] | None = None) -> str:
    name = repo["full_name"]
    fallback = (f"Este repositorio tiene {analysis['stats'].get('archivos_py', 0)} archivos Python y "
                f"{analysis['stats'].get('funciones', 0)} funciones. "
                f"Patrones detectados: {', '.join(analysis['patrones']) or 'ninguno destacable'}.")
    antes = llm.USO["ok"]
    resumen = explain(cfg, f"Explica didácticamente en español este análisis de un repo: {analysis}", fallback)
    origen = f"modelo ({llm.ultimo_modelo})" if llm.USO["ok"] > antes else "plantilla de respaldo (sin modelo o el modelo falló)"

    L = [f"# {name}", "", f"- Estrellas: {repo['stars']} · Licencia: {repo['license']} · Puntuación: {repo['score']}",
         f"- Calidad medida (docs, tipos, tests): {analysis['calidad']}/100", f"- Redacción del resumen: {origen}", "",
         "## Qué hace y cómo está hecho", resumen, "", "## Patrones y técnicas"]
    L += [f"- {p}" for p in analysis["patrones"]] or ["- (ninguno detectado)"]
    L += ["", "## Errores comunes encontrados"]
    L += [f"- {k}: {v} vez/veces" for k, v in analysis["malas_practicas"].items()] or ["- Ninguno detectado"]
    if analysis.get("herramientas"):
        L += ["", "## Herramientas de análisis estático"]
        L += [f"- **{n}**: " + (r["resumen"] if "error" not in r else f"no disponible ({r['error']})")
              for n, r in analysis["herramientas"].items()]
    L += ["", "## Experimentos (prueba y error)"]
    for e in experiments:
        L.append(f"- `{e['strategy']}` → **{e['outcome']}** ({e['duration']}s)")
    L += ["", "## Qué aprendí"]
    L += [f"- **{l['category']}**: {l['text']}" for l in lessons] or ["- Sin lecciones nuevas"]
    if related:  # memoria: conexiones con lo aprendido en repos anteriores
        L += ["", "## Recuerdos relacionados (de repos anteriores)"]
        L += [f"- ({h['kind']} · {h['ref']}) {h['snippet']}" for h in related]
    text = "\n".join(L) + "\n"
    (cfg.knowledge_dir / f"{name.replace('/', '__')}.md").write_text(text)
    return text


def write_cycle(cfg: Config, cycle: int, topic: str, summary: list[str]) -> None:
    head = f"# Ciclo {cycle} — {datetime.now():%Y-%m-%d %H:%M}\n\nTema: **{topic}**\n\n"
    (cfg.journal_dir / f"ciclo_{cycle:06d}.md").write_text(head + "\n".join(f"- {s}" for s in summary) + "\n")
