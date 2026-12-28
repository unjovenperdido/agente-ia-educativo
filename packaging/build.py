"""Construye la app descargable (solo librería estándar):
  dist/agente-ia.pyz            ejecutable con `python3 agente-ia.pyz` (un solo archivo)
  dist/agente-ia_<ver>_all.deb  paquete para Linux Mint/Ubuntu/Debian (menú de aplicaciones + comando `agente-ia`)
  dist/SHA256SUMS               sumas de verificación para comprobar la descarga
Uso: python3 packaging/build.py [versión]"""
from __future__ import annotations

import hashlib
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import zipapp
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DIST = RAIZ / "dist"
MAIN = "import sys\nimport agent\n\nif len(sys.argv) == 1:\n    sys.argv.append('--app')   # doble clic / sin argumentos: abre el panel local\nagent.main()\n"


def construir_pyz(destino: Path) -> Path:
    with tempfile.TemporaryDirectory() as tmp:
        st = Path(tmp) / "app"
        st.mkdir()
        for f in (RAIZ / "agente_ia").glob("*.py"):
            shutil.copy2(f, st / f.name)
        (st / "__main__.py").write_text(MAIN)
        destino.parent.mkdir(parents=True, exist_ok=True)
        zipapp.create_archive(st, destino, interpreter="/usr/bin/env python3", compressed=True)
    destino.chmod(0o755)
    return destino


def construir_deb(pyz: Path, version: str, destino_dir: Path) -> Path | None:
    if not shutil.which("dpkg-deb"):
        return None
    with tempfile.TemporaryDirectory() as tmp:
        r = Path(tmp) / "pkg"
        for d in ("DEBIAN", "opt/agente-ia", "usr/bin", "usr/share/applications", "usr/share/icons/hicolor/scalable/apps"):
            (r / d).mkdir(parents=True)
        shutil.copy2(pyz, r / "opt/agente-ia/agente-ia.pyz")
        (r / "usr/bin/agente-ia").write_text('#!/bin/sh\nexec python3 /opt/agente-ia/agente-ia.pyz "$@"\n')
        (r / "usr/bin/agente-ia").chmod(0o755)
        (r / "usr/share/applications/agente-ia.desktop").write_text(
            "[Desktop Entry]\nType=Application\nName=Agente IA\nComment=Asistente y escuela de programación, local y gratuito\n"
            "Exec=agente-ia\nIcon=agente-ia\nTerminal=false\nCategories=Development;Utility;\n")
        shutil.copy2(RAIZ / "packaging/agente-ia.svg", r / "usr/share/icons/hicolor/scalable/apps/agente-ia.svg")
        (r / "DEBIAN/control").write_text(
            f"Package: agente-ia\nVersion: {version}\nSection: utils\nPriority: optional\nArchitecture: all\n"
            "Depends: python3 (>= 3.11)\nRecommends: ffmpeg, poppler-utils\nMaintainer: agente-ia <noreply@example.invalid>\n"
            "Description: Agente de IA local y gratuito\n Panel local (solo 127.0.0.1) con asistente de herramientas y escuela de\n"
            " programación. No incluye telemetría. El código generado solo se ejecuta si se verifica el aislamiento (Landlock o bubblewrap).\n")
        for p in r.rglob("*"):                       # permisos limpios y reproducibles
            if p.is_dir():
                p.chmod(0o755)
            elif not (p.stat().st_mode & stat.S_IXUSR):
                p.chmod(0o644)
        out = destino_dir / f"agente-ia_{version}_all.deb"
        subprocess.run(["dpkg-deb", "--root-owner-group", "--build", str(r), str(out)], check=True,
                       capture_output=True)
    return out


def sumas(archivos: list[Path], destino: Path) -> None:
    destino.write_text("".join(f"{hashlib.sha256(a.read_bytes()).hexdigest()}  {a.name}\n" for a in archivos))


def main() -> None:
    version = sys.argv[1].lstrip("v") if len(sys.argv) > 1 else "0.1.0"
    DIST.mkdir(exist_ok=True)
    pyz = construir_pyz(DIST / "agente-ia.pyz")
    deb = construir_deb(pyz, version, DIST)
    sumas([a for a in (pyz, deb) if a], DIST / "SHA256SUMS")
    print("\n".join(str(p) for p in (pyz, deb, DIST / "SHA256SUMS") if p))


if __name__ == "__main__":
    main()
