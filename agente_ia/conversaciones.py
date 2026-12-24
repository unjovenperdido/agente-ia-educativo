"""Conversaciones guardadas (SQLite local): el panel de Linux recuerda tus chats entre sesiones, muestra cómo razonó
el asistente (los pasos) y exporta a Markdown. Todo queda en tu equipo; puedes borrar cualquier conversación."""
from __future__ import annotations

import json
import time

from db import DB

ESQUEMA = """
CREATE TABLE IF NOT EXISTS conv(id INTEGER PRIMARY KEY AUTOINCREMENT, titulo TEXT, ts REAL);
CREATE TABLE IF NOT EXISTS msg(id INTEGER PRIMARY KEY AUTOINCREMENT, conv INTEGER, rol TEXT, texto TEXT, pasos TEXT, ts REAL);
CREATE INDEX IF NOT EXISTS idx_msg_conv ON msg(conv, id);
"""


def _init(db: DB) -> None:
    db.conn.executescript(ESQUEMA)


def crear(db: DB, titulo: str = "Conversación nueva") -> int:
    _init(db)
    with db.conn:
        return db.conn.execute("INSERT INTO conv(titulo,ts) VALUES(?,?)", (titulo[:80], time.time())).lastrowid


def listar(db: DB, limite: int = 50) -> list[dict]:
    _init(db)
    return [dict(r) for r in db.conn.execute(
        "SELECT c.id, c.titulo, c.ts, (SELECT COUNT(*) FROM msg m WHERE m.conv=c.id) n FROM conv c ORDER BY c.ts DESC LIMIT ?",
        (limite,))]


def mensajes(db: DB, conv: int) -> list[dict]:
    _init(db)
    out = []
    for r in db.conn.execute("SELECT rol, texto, pasos, ts FROM msg WHERE conv=? ORDER BY id", (conv,)):
        out.append({"rol": r["rol"], "texto": r["texto"], "pasos": json.loads(r["pasos"] or "[]"), "ts": r["ts"]})
    return out


def agregar(db: DB, conv: int, rol: str, texto: str, pasos: list | None = None) -> None:
    _init(db)
    with db.conn:
        db.conn.execute("INSERT INTO msg(conv,rol,texto,pasos,ts) VALUES(?,?,?,?,?)",
                        (conv, rol, texto, json.dumps(pasos or [], ensure_ascii=False), time.time()))
        n = db.conn.execute("SELECT COUNT(*) FROM msg WHERE conv=?", (conv,)).fetchone()[0]
        if rol == "user" and n == 1:       # el título es el principio de la primera pregunta
            db.conn.execute("UPDATE conv SET titulo=? WHERE id=?", (" ".join(texto.split())[:60], conv))
        db.conn.execute("UPDATE conv SET ts=? WHERE id=?", (time.time(), conv))


def existe(db: DB, conv: int) -> bool:
    _init(db)
    return db.conn.execute("SELECT 1 FROM conv WHERE id=?", (conv,)).fetchone() is not None


def borrar(db: DB, conv: int) -> None:
    _init(db)
    with db.conn:
        db.conn.execute("DELETE FROM msg WHERE conv=?", (conv,))
        db.conn.execute("DELETE FROM conv WHERE id=?", (conv,))


def historial(db: DB, conv: int, max_msgs: int = 10) -> list[dict]:
    """Últimos turnos como mensajes de chat (solo texto) para dar contexto al modelo."""
    ms = [{"role": "user" if m["rol"] == "user" else "assistant", "content": m["texto"][:2000]}
          for m in mensajes(db, conv)]
    return ms[-max_msgs:]


def exportar_md(db: DB, conv: int) -> str:
    _init(db)
    r = db.conn.execute("SELECT titulo FROM conv WHERE id=?", (conv,)).fetchone()
    lineas = [f"# {r['titulo'] if r else 'Conversación'}", ""]
    for m in mensajes(db, conv):
        lineas.append(f"**{'Tú' if m['rol'] == 'user' else 'Asistente'}:** {m['texto']}\n")
        if m["pasos"]:
            lineas.append("<details><summary>Cómo lo resolvió</summary>\n\n" + "\n".join(f"- {p}" for p in m["pasos"]) + "\n\n</details>\n")
    return "\n".join(lineas)
