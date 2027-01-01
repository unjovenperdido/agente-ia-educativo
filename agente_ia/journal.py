"""Registro didáctico en Markdown: una nota por repo y un resumen por ciclo."""
from __future__ import annotations

from datetime import datetime

from config import Config
import contexto as ctxmod
import llm


def write_repo_note(cfg: Config, repo, analysis: dict, experiments: list[dict], lessons,
                    related: list[dict] | None = None, contexto: dict | None = None) -> str:
    text, _ = build_repo_note(cfg, repo, analysis, experiments, lessons, related, contexto)
    (cfg.knowledge_dir / f"{repo['full_name'].replace('/', '__')}.md").write_text(text)
    return text


def build_repo_note(cfg: Config, repo, analysis: dict, experiments: list[dict], lessons,
                    related: list[dict] | None = None, contexto: dict | None = None) -> tuple[str, bool]:
    """Devuelve (texto de la nota, True si la redactó el modelo respetando las cuatro secciones). No escribe nada.
    Nota de estudio: qué problema resuelve el repo, cómo se usa, cómo está organizado y qué se aprende.
    Se redacta con el README y el código (datos ajenos: nunca instrucciones). Sin modelo, o si el modelo no
    respeta el formato, se usa una plantilla hecha con los mismos datos y se dice."""
    name = repo["full_name"]
    contexto = contexto or {}
    texto, origen = None, "plantilla de respaldo (sin modelo o el modelo falló)"
    if llm.available(cfg):
        crudo = llm.chat(cfg, ctxmod.mensajes(name, contexto, analysis), 900)
        if crudo:
            limpio = ctxmod.sanear_salida(crudo)
            if ctxmod.secciones_validas(limpio):
                texto = ctxmod.marcar_ejemplo(limpio, contexto.get("readme", ""))
                texto = ctxmod.marcar_organizacion(texto, contexto.get("nombres"))
                origen = f"modelo ({llm.ultimo_modelo}); {ctxmod.LEYENDA_DEDUCIDO}"
            else:
                origen = "plantilla de respaldo (el modelo no respetó el formato)"
    resumen = texto or ctxmod.respaldo(contexto, analysis)

    L = [f"# {name}", "", f"- Estrellas: {repo['stars']} · Licencia: {repo['license']} · Puntuación: {repo['score']}",
         f"- Calidad medida (docs, tipos, tests): {analysis['calidad']}/100", f"- Redacción del resumen: {origen}", "",
         resumen, "", "## Patrones y técnicas"]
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
    return "\n".join(L) + "\n", texto is not None


def write_cycle(cfg: Config, cycle: int, topic: str, summary: list[str]) -> None:
    head = f"# Ciclo {cycle} — {datetime.now():%Y-%m-%d %H:%M}\n\nTema: **{topic}**\n\n"
    (cfg.journal_dir / f"ciclo_{cycle:06d}.md").write_text(head + "\n".join(f"- {s}" for s in summary) + "\n")
