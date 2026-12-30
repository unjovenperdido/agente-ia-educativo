#!/usr/bin/env python3
"""Valida y extrae el paquete de estado (estado.tgz) antes de publicarlo en la rama «estado».

Se ejecuta desde el código de `main` (de confianza), nunca desde el contenido del paquete.
Solo admite archivos y carpetas normales, con rutas relativas dentro del destino, sin carpetas de git ni de
flujos de trabajo, y con topes de tamaño y de cantidad. Cualquier otra cosa: error y no se publica nada.

Uso: validar_estado.py estado.tgz destino/
"""
from __future__ import annotations

import sys
import tarfile
from pathlib import Path, PurePosixPath

MAX_BYTES = 400 * 2**20
MAX_ARCHIVOS = 20000
PROHIBIDOS = {".git", ".github", ".gitmodules", ".gitattributes"}


class EstadoInvalido(Exception):
    pass


def validar(tgz: Path, max_bytes: int = MAX_BYTES, max_archivos: int = MAX_ARCHIVOS) -> list[tarfile.TarInfo]:
    try:
        tf = tarfile.open(tgz, "r:gz")
    except (tarfile.TarError, OSError) as e:
        raise EstadoInvalido(f"no se puede abrir el paquete: {type(e).__name__}") from e
    total, n, ok = 0, 0, []
    with tf:
        for m in tf:
            n += 1
            if n > max_archivos:
                raise EstadoInvalido("demasiados archivos")
            nombre = m.name
            p = PurePosixPath(nombre)
            if p.is_absolute() or ".." in p.parts or "\x00" in nombre or "\\" in nombre:
                raise EstadoInvalido(f"ruta no permitida: {nombre[:80]!r}")
            if any(parte in PROHIBIDOS for parte in p.parts):
                raise EstadoInvalido(f"carpeta o archivo reservado: {nombre[:80]!r}")
            if not (m.isfile() or m.isdir()):
                raise EstadoInvalido(f"tipo de entrada no permitido: {nombre[:80]!r}")
            total += m.size if m.isfile() else 0
            if total > max_bytes:
                raise EstadoInvalido("el paquete es demasiado grande")
            ok.append(m)
    return ok


def extraer(tgz: Path, destino: Path, **topes) -> int:
    miembros = validar(tgz, **topes)
    destino.mkdir(parents=True, exist_ok=True)
    with tarfile.open(tgz, "r:gz") as tf:
        for m in miembros:
            m.mode = 0o755 if m.isdir() else 0o644      # sin bits especiales
            m.uid = m.gid = 0
            m.uname = m.gname = ""
            tf.extract(m, destino, filter="data")
    return len(miembros)


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__)
        return 2
    try:
        n = extraer(Path(argv[1]), Path(argv[2]))
    except EstadoInvalido as e:
        print(f"ERROR: paquete de estado rechazado ({e}). No se publica nada.")
        return 1
    print(f"Paquete de estado válido: {n} entradas.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
