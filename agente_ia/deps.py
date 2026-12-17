"""Entorno virtual por repo (opcional). Solo instala wheels: --only-binary evita ejecutar setup.py ajeno."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from config import Config


def prepare_python(cfg: Config, root: Path, log) -> str:
    """Devuelve el intérprete a usar: el del venv del repo si se pudo preparar, si no el actual."""
    req = root / "requirements.txt"
    if not cfg.install_deps or not req.exists():
        return sys.executable
    venv = root.parent / "venv"
    env = {"PATH": "/usr/bin:/bin", "HOME": str(root.parent), "PIP_NO_INPUT": "1"}
    try:
        subprocess.run([sys.executable, "-m", "venv", str(venv)], check=True, timeout=120,
                       capture_output=True, env=env)
        py = str(venv / "bin" / "python")
        subprocess.run([py, "-m", "pip", "install", "-q", "--disable-pip-version-check",
                        "--only-binary=:all:", "-r", str(req)],
                       check=True, timeout=300, capture_output=True, env=env)
        return py
    except Exception as e:  # sin red, dependencias sin wheel, timeout...
        log.warning("No se pudo preparar el venv (%s); se usa el intérprete base", type(e).__name__)
        return sys.executable
