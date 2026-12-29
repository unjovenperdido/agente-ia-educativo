"""Memoria local con recuperación por relevancia (SQLite FTS5 + ranking BM25). Gratis, sin dependencias.

Todo lo que el agente aprende (lecciones y notas de repos) se indexa y se puede consultar:
    python agent.py --ask "cómo manejar timeouts en pruebas"
"""
from __future__ import annotations

import re

from config import Config
from db import DB
from llm import explain


STOPWORDS = {"que", "con", "los", "las", "una", "uno", "por", "para", "del", "como", "cuando", "hacer", "esto",
             "esta", "este", "pero", "sus", "cual", "donde", "sobre", "entre", "más", "mas", "muy", "the", "and"}


def recall(db: DB, query: str, k: int = 5, exclude_ref: str | None = None, kind: str | None = None) -> list[dict]:
    """Devuelve los k recuerdos más relevantes: [{kind, ref, snippet}]. `kind`: 'leccion' o 'nota'."""
    if not db.has_fts:
        return []
    words = [w for w in re.findall(r"\w{3,}", query.lower()) if w not in STOPWORDS]
    terms = list(dict.fromkeys(words))[:12]
    if not terms:
        return []
    match = " OR ".join(f'"{t}"' for t in terms)
    sql = ("SELECT rowid AS rid, kind, ref, snippet(memory_fts, 2, '[', ']', '…', 24) AS s FROM memory_fts "
           "WHERE memory_fts MATCH ?" + (" AND kind = ?" if kind else "") + " ORDER BY bm25(memory_fts) LIMIT ?")
    args = (match, kind, k + 5) if kind else (match, k + 5)
    rows = db.conn.execute(sql, args).fetchall()
    filas = [r for r in rows if r["ref"] != exclude_ref][:k]
    db.tocar([r["rid"] for r in filas])
    return [{"kind": r["kind"], "ref": r["ref"], "snippet": r["s"].replace("\n", " ")} for r in filas]


def ask(cfg: Config, db: DB, question: str, k: int = 5) -> str:
    """Responde usando solo lo que el agente ha aprendido. Con LLM local mejora la redacción."""
    # Primero lecciones concretas (más útiles), y las notas de repos completan el contexto
    hits = recall(db, question, k, kind="leccion")
    hits += recall(db, question, max(2, k - len(hits)), kind="nota")
    hits = hits[:k]
    if not hits:
        return "Todavía no recuerdo nada relacionado con eso. Déjame estudiar más repositorios."
    ctx = "\n".join(f"- ({h['kind']} · {h['ref']}) {h['snippet']}" for h in hits)
    fallback = "Esto es lo más relacionado que recuerdo:\n" + ctx
    prompt = ("Responde en español, de forma clara y didáctica, usando SOLO este contexto. "
              f"Si no alcanza, dilo.\n\nPregunta: {question}\n\nContexto:\n{ctx}")
    return explain(cfg, prompt, fallback)
