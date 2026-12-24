"""Base de conocimiento personal (idea de OpenJarvis memory/retrieval): subes tus textos y el asistente los consulta.
Todo local: trozos indexados con SQLite FTS5 (BM25). Formatos: texto plano/markdown/código/csv/json y PDF (si hay `pdftotext`)."""
from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

from db import DB
from memory import STOPWORDS

MAX_BYTES = 5_000_000
TROZO = 900
SOLAPE = 120
TEXTO = {".txt", ".md", ".markdown", ".csv", ".json", ".py", ".js", ".ts", ".html", ".css", ".log", ".yml", ".yaml",
         ".toml", ".ini", ".rst", ".java", ".c", ".h", ".cpp", ".go", ".rs", ".sh", ".sql", ".tex"}
ESQUEMA = "CREATE TABLE IF NOT EXISTS docs(id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT, chars INTEGER, trozos INTEGER, ts REAL);"


def nombre_seguro(n: str) -> str:
    n = Path(str(n)).name                              # sin carpetas ni ..
    n = re.sub(r"[^\w.\- ]", "_", n, flags=re.UNICODE).strip(" .")[:100]
    return n or "archivo"


def extraer_texto(nombre: str, datos: bytes) -> str:
    ext = Path(nombre).suffix.lower()
    if len(datos) > MAX_BYTES:
        raise ValueError("archivo demasiado grande (máx. 5 MB)")
    if ext == ".pdf":
        if not shutil.which("pdftotext"):
            raise ValueError("para PDF instala poppler-utils (sudo apt install poppler-utils)")
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "x.pdf").write_bytes(datos)
            r = subprocess.run(["pdftotext", "-q", "x.pdf", "-"], cwd=d, capture_output=True, timeout=60)
            if r.returncode != 0:
                raise ValueError("no se pudo leer el PDF")
            return r.stdout.decode("utf-8", "replace")
    if ext in TEXTO or not ext:
        if b"\x00" in datos[:2000]:
            raise ValueError("parece un archivo binario")
        return datos.decode("utf-8", "replace")
    raise ValueError(f"formato {ext} no admitido (usa texto, markdown, código, csv, json o PDF)")


def trocear(texto: str) -> list[str]:
    texto = re.sub(r"[ \t]+", " ", texto)
    texto = re.sub(r"\n{3,}", "\n\n", texto).strip()
    out, i = [], 0
    while i < len(texto):
        fin = min(len(texto), i + TROZO)
        if fin < len(texto):                           # corta en un salto de párrafo/frase si lo hay cerca
            corte = max(texto.rfind("\n\n", i, fin), texto.rfind(". ", i, fin))
            if corte > i + TROZO // 2:
                fin = corte + 1
        out.append(texto[i:fin].strip())
        if fin >= len(texto):
            break
        i = max(fin - SOLAPE, i + 1)
    return [t for t in out if t]


def agregar(db: DB, nombre: str, datos: bytes) -> dict:
    nombre = nombre_seguro(nombre)
    texto = extraer_texto(nombre, datos)
    trozos = trocear(texto)
    if not trozos:
        raise ValueError("el archivo no tiene texto")
    db.conn.execute(ESQUEMA)
    with db.conn:
        did = db.conn.execute("INSERT INTO docs(nombre,chars,trozos,ts) VALUES(?,?,?,?)",
                              (nombre, len(texto), len(trozos), time.time())).lastrowid
    for n, t in enumerate(trozos):
        db.index("doc", f"doc:{did}:{n}:{nombre}", t)
    return {"id": did, "nombre": nombre, "trozos": len(trozos)}


def listar(db: DB) -> list[dict]:
    db.conn.execute(ESQUEMA)
    return [dict(r) for r in db.conn.execute("SELECT id, nombre, chars, trozos, ts FROM docs ORDER BY id DESC")]


def borrar(db: DB, did: int) -> None:
    db.conn.execute(ESQUEMA)
    with db.conn:
        if db.has_fts:
            db.conn.execute("DELETE FROM memory_fts WHERE kind='doc' AND ref LIKE ?", (f"doc:{int(did)}:%",))
        db.conn.execute("DELETE FROM docs WHERE id=?", (int(did),))


def buscar(db: DB, consulta: str, k: int = 4) -> list[dict]:
    """[{doc, texto}] con los trozos más relevantes (BM25). Sin coincidencias: lista vacía."""
    if not db.has_fts:
        return []
    terminos = list(dict.fromkeys(w for w in re.findall(r"\w{3,}", consulta.lower()) if w not in STOPWORDS))[:12]
    if not terminos:
        return []
    match = " OR ".join(f'"{t}"' for t in terminos)
    filas = db.conn.execute("SELECT ref, text FROM memory_fts WHERE memory_fts MATCH ? AND kind='doc' "
                            "ORDER BY bm25(memory_fts) LIMIT ?", (match, k)).fetchall()
    return [{"doc": r["ref"].split(":", 3)[3], "texto": r["text"]} for r in filas]
