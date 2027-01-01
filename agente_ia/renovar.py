"""Renovar notas antiguas (`--renovar-notas N`): reescribe pocas notas por vez con el formato nuevo.

Reglas:
  - Pocas por vez (tope `cfg.renovar_max`) y con pausa entre llamadas, para respetar el cupo gratuito del modelo.
  - Sin modelo, no se renueva nada: una plantilla no mejora una nota antigua.
  - La nota antigua NO se toca hasta que la nueva está completa y la redactó el modelo con las cuatro secciones.
    Si algo falla (descarga, modelo, formato), la antigua se queda tal cual y el fallo se anota.
  - Si el modelo se agota (cupo) o falla dos veces seguidas, se para: no se insiste.
  - El repositorio se descarga y se lee (README, estructura, docstrings, análisis estático); aquí NO se ejecuta su código.
"""
from __future__ import annotations

import os
import shutil
import time

import llm
from analyzer import analyze_repo
from config import Config
from contexto import extraer_contexto, formato_nuevo
from db import DB
from journal import build_repo_note
from plugins import run_tools

MAX_FALLOS_SEGUIDOS = 2
MAX_INTENTOS_POR_REPO = 2


def candidatas(db: DB, n: int) -> list[dict]:
    """Repos estudiados cuya nota sigue en el formato antiguo, de mayor a menor puntuación."""
    filas = db.conn.execute(
        "SELECT full_name, topic, stars, pushed_at, license, size_kb, description, score FROM repos "
        "WHERE status='done' ORDER BY score DESC").fetchall()
    notas = {r["ref"]: r["text"] for r in
             db.conn.execute("SELECT ref, text FROM memory_fts WHERE kind='nota'").fetchall()}
    out = []
    for f in filas:
        nombre = f["full_name"]
        if nombre not in notas or formato_nuevo(notas[nombre]):
            continue                                              # sin nota, o ya renovada
        if int(db.kv_get(f"renovar_fallos:{nombre}", 0)) >= MAX_INTENTOS_POR_REPO:
            continue                                              # no se insiste con un repo que ya falló dos veces
        out.append(dict(f))
        if len(out) >= n:
            break
    return out


def _reemplazar_nota(cfg: Config, db: DB, nombre: str, texto: str) -> None:
    """Sustitución atómica: archivo temporal + os.replace, y la memoria se cambia en una sola transacción."""
    destino = cfg.knowledge_dir / f"{nombre.replace('/', '__')}.md"
    tmp = destino.with_suffix(".md.nueva")
    tmp.write_text(texto)
    os.replace(tmp, destino)
    if db.has_fts:
        with db.conn:
            db.conn.execute("DELETE FROM memory_fts WHERE kind='nota' AND ref=?", (nombre,))
            cur = db.conn.execute("INSERT INTO memory_fts(kind,ref,text) VALUES('nota',?,?)", (nombre, texto[:4000]))
            db.conn.execute("INSERT OR IGNORE INTO memoria_meta(rid,creado,usos) VALUES(?,?,0)", (cur.lastrowid, time.time()))


def _renovar_una(cfg: Config, db: DB, gh, log, repo: dict) -> tuple[bool, str]:
    nombre = repo["full_name"]
    dest = cfg.repos_dir / nombre.replace("/", "__")
    try:
        gh.fetch(repo, dest)
        analisis = analyze_repo(dest)
        analisis["herramientas"] = run_tools(cfg, dest, log)
        contexto = extraer_contexto(dest)
    except Exception as e:
        return False, f"no se pudo leer el repositorio ({type(e).__name__})"
    finally:
        shutil.rmtree(dest, ignore_errors=True)
    experimentos = [{"strategy": r["strategy"], "outcome": r["outcome"], "duration": round(r["duration"] or 0, 1)}
                    for r in db.conn.execute("SELECT strategy,outcome,duration FROM experiments WHERE repo=? ORDER BY id", (nombre,))]
    lecciones = [dict(r) for r in db.conn.execute("SELECT category,text FROM lessons WHERE repo=? ORDER BY id", (nombre,))]
    texto, del_modelo = build_repo_note(cfg, repo, analisis, experimentos, lecciones, None, contexto)
    if not del_modelo:
        return False, "el modelo no respondió o no respetó el formato" + (f" ({llm.ultimo_error})" if llm.ultimo_error else "")
    _reemplazar_nota(cfg, db, nombre, texto)
    return True, "renovada"


def renovar(cfg: Config, db: DB, gh, log, n: int, pausa_s: float | None = None) -> dict:
    """Renueva hasta `n` notas (tope cfg.renovar_max). Devuelve un resumen con lo hecho y lo que se conservó."""
    n = max(0, min(int(n), cfg.renovar_max))
    res = {"pedidas": n, "renovadas": [], "conservadas": [], "pendientes_antes": 0, "parada": ""}
    if cfg.simulate:
        res["parada"] = "hace falta --real: en simulación los repositorios son falsos"
        return res
    if not llm.available(cfg):
        res["parada"] = "no hay modelo configurado: sin modelo no se renueva nada (las notas antiguas se conservan)"
        return res
    pausa = cfg.renovar_pausa_s if pausa_s is None else pausa_s
    res["pendientes_antes"] = len(candidatas(db, 10_000))
    seguidos = 0
    for i, repo in enumerate(candidatas(db, n)):
        if i:
            time.sleep(pausa)
        try:
            ok, motivo = _renovar_una(cfg, db, gh, log, repo)
        except Exception as e:                                    # ni un fallo raro pierde la nota antigua
            ok, motivo = False, f"error inesperado ({type(e).__name__})"
        nombre = repo["full_name"]
        if ok:
            seguidos = 0
            res["renovadas"].append(nombre)
            log.info("Nota renovada: %s", nombre)
            continue
        seguidos += 1
        db.kv_set(f"renovar_fallos:{nombre}", int(db.kv_get(f"renovar_fallos:{nombre}", 0)) + 1)
        res["conservadas"].append((nombre, motivo))
        log.warning("Nota NO renovada (se conserva la antigua): %s — %s", nombre, motivo)
        if seguidos >= MAX_FALLOS_SEGUIDOS:
            res["parada"] = f"{MAX_FALLOS_SEGUIDOS} fallos seguidos: se para para no gastar el cupo del modelo"
            break
    return res


def resumen(res: dict) -> str:
    l = [f"Notas renovadas: {len(res['renovadas'])} de {res['pedidas']} pedidas"
         f" (antes había {res['pendientes_antes']} con el formato antiguo)."]
    l += [f"  + {r}" for r in res["renovadas"]]
    l += [f"  = se conserva la antigua: {r} — {m}" for r, m in res["conservadas"]]
    if res["parada"]:
        l.append(f"Parada: {res['parada']}")
    return "\n".join(l)
