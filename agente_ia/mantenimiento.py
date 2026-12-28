"""«Sueño» del agente: consolida y olvida lo que ya no sirve, para poder funcionar meses en un disco pequeño.

Qué se olvida y qué NO:
  * Se puede olvidar lo que el agente aprendió por su cuenta: lecciones, notas de repositorios, arreglos, ejercicios resueltos.
  * NUNCA se olvida solo lo que viene de la persona: documentos que subió (`doc`), hechos sobre ella (`hecho`) y notas del asistente
    (`nota_asistente`). Eso solo lo borra la persona (panel → Memoria/Documentos). El agente tampoco lee archivos personales:
    solo lo que se le entrega explícitamente.
Criterio: valor = (1 + usos) · 0.5^(días sin usar / vida media). Se olvida si valor < umbral, si es un duplicado exacto, o si se
supera el tope de recuerdos (caen primero los de menor valor). Todo lo olvidado queda anotado en conocimiento/OLVIDO.md.
Es lo que un modelo de lenguaje NO hace por sí mismo: sus pesos no cambian; lo que se renueva es la memoria, las habilidades y los datos.
"""
from __future__ import annotations

import re
import time
from pathlib import Path

from config import Config
from db import DB

PROPIOS = ("leccion", "nota", "arreglo", "ejercicio", "resumen")        # el agente puede olvidarlos
DIA = 86400.0


def valor(usos: int, creado: float, ultimo_uso: float | None, ahora: float, vida_media_dias: float) -> float:
    sin_usar = max(0.0, ahora - max(ultimo_uso or 0.0, creado or 0.0)) / DIA
    return (1 + usos) * 0.5 ** (sin_usar / max(vida_media_dias, 0.1))


def _norm(t: str) -> str:
    return re.sub(r"\W+", " ", t.lower()).strip()


def _registrar_olvido(cfg: Config, lineas: list[str]) -> None:
    if not lineas:
        return
    f = cfg.knowledge_dir / "OLVIDO.md"
    f.parent.mkdir(parents=True, exist_ok=True)
    previo = f.read_text(encoding="utf-8").splitlines()[4:] if f.exists() else []
    cab = ["# Lo que el agente decidió olvidar", "", "Más reciente arriba; se conservan las últimas 200 entradas.", ""]
    f.write_text("\n".join(cab + (lineas + previo)[:200]) + "\n", encoding="utf-8")


def ejecutar(cfg: Config, db: DB, ahora: float | None = None) -> dict:
    """Un ciclo de sueño. Devuelve contadores; es idempotente y seguro de repetir."""
    ahora = ahora or time.time()
    inf = {"olvidados_por_desuso": 0, "duplicados": 0, "por_tope": 0, "protegidos": 0, "experimentos_podados": 0,
           "trazas_podadas": 0, "lecciones_podadas": 0, "log_recortado": False}
    if db.has_fts:
        with db.conn:   # recuerdos antiguos sin metadatos (de versiones previas): empiezan hoy, no se borran de golpe
            db.conn.execute("INSERT OR IGNORE INTO memoria_meta(rid,creado,usos) SELECT rowid, ?, 0 FROM memory_fts", (ahora,))
            db.conn.execute("DELETE FROM memoria_meta WHERE rid NOT IN (SELECT rowid FROM memory_fts)")
        marcas = ",".join("?" * len(PROPIOS))
        filas = db.conn.execute(
            f"SELECT f.rowid AS rid, f.kind, f.ref, f.text, m.creado, m.ultimo_uso, m.usos, m.fijado "
            f"FROM memory_fts f JOIN memoria_meta m ON m.rid = f.rowid WHERE f.kind IN ({marcas})", PROPIOS).fetchall()
        inf["protegidos"] = db.conn.execute(
            f"SELECT COUNT(*) c FROM memory_fts WHERE kind NOT IN ({marcas})", PROPIOS).fetchone()["c"]
        borrar: dict[int, str] = {}
        vivos = []
        for r in filas:
            if r["fijado"]:
                continue
            v = valor(r["usos"], r["creado"], r["ultimo_uso"], ahora, cfg.olvido_vida_media_dias)
            if v < cfg.olvido_umbral:
                borrar[r["rid"]] = f"{r['kind']} · {r['ref']}: {r['text'][:140]!r} (sin uso, valor {v:.2f})"
                inf["olvidados_por_desuso"] += 1
            else:
                vivos.append((v, r))
        # duplicados exactos (mismo tipo y texto normalizado): se queda el más usado
        vistos: dict[tuple[str, str], tuple[int, int]] = {}
        for v, r in sorted(vivos, key=lambda x: (-x[1]["usos"], x[1]["rid"])):
            k = (r["kind"], _norm(r["text"]))
            if k in vistos:
                borrar[r["rid"]] = f"{r['kind']} · {r['ref']}: duplicado de otro recuerdo"
                inf["duplicados"] += 1
            else:
                vistos[k] = (r["rid"], r["usos"])
        # tope total: caen los de menor valor
        restantes = [(v, r) for v, r in vivos if r["rid"] not in borrar]
        exceso = len(restantes) - cfg.olvido_max_recuerdos
        if exceso > 0:
            for v, r in sorted(restantes, key=lambda x: x[0])[:exceso]:
                borrar[r["rid"]] = f"{r['kind']} · {r['ref']}: {r['text'][:140]!r} (tope de memoria, valor {v:.2f})"
                inf["por_tope"] += 1
        if borrar:
            with db.conn:
                db.conn.executemany("DELETE FROM memory_fts WHERE rowid=?", [(r,) for r in borrar])
                db.conn.executemany("DELETE FROM memoria_meta WHERE rid=?", [(r,) for r in borrar])
            fecha = time.strftime("%Y-%m-%d", time.localtime(ahora))
            _registrar_olvido(cfg, [f"- {fecha} · {m}" for m in borrar.values()])
    # datos voluminosos y viejos: se conserva lo importante (resultado), se suelta el ruido
    c = db.conn
    with c:
        inf["experimentos_podados"] = c.execute(
            "UPDATE experiments SET stdout='', stderr='' WHERE ts < ? AND (stdout!='' OR stderr!='')", (ahora - 30 * DIA,)).rowcount
        inf["trazas_podadas"] = c.execute("DELETE FROM traces WHERE ts < ?", (ahora - 60 * DIA,)).rowcount
        inf["lecciones_podadas"] = c.execute(
            "DELETE FROM lessons WHERE id NOT IN (SELECT id FROM lessons ORDER BY id DESC LIMIT 3000)").rowcount
    log = cfg.base_dir / "agente.log"
    if log.exists() and log.stat().st_size > 2 * 2**20:
        cola = log.read_bytes()[-(2**20):]
        log.write_bytes(cola[cola.find(b"\n") + 1:])
        inf["log_recortado"] = True
    if inf["olvidados_por_desuso"] + inf["duplicados"] + inf["por_tope"] > 0:
        try:
            db.conn.execute("VACUUM")          # devuelve el espacio al disco
        except Exception:
            pass
    db.kv_set("ultimo_mantenimiento", str(ahora))
    return inf


def resumen(inf: dict) -> str:
    return (f"Sueño: olvidó {inf['olvidados_por_desuso']} por desuso, {inf['duplicados']} duplicados y {inf['por_tope']} por tope; "
            f"conserva {inf['protegidos']} recuerdos de la persona (intocables); podó {inf['experimentos_podados']} salidas, "
            f"{inf['trazas_podadas']} trazas y {inf['lecciones_podadas']} lecciones antiguas.")
