"""Ejecución acotada: tiempo, memoria, tamaño de archivos, entorno mínimo y grupo de procesos.

IMPORTANTE: esto reduce riesgos pero NO es un aislamiento total. Para código realmente
desconocido usa además una VM, Docker (--network none) o bubblewrap (use_bwrap=True).
"""
from __future__ import annotations

import os
import shutil
import signal
import subprocess
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path

from config import Config

MAX_OUT = 4000


@dataclass
class RunResult:
    returncode: int
    timed_out: bool
    duration: float
    stdout: str
    stderr: str


def _limits(cfg: Config):
    def apply():
        import resource
        mem = cfg.sandbox_mem_mb * 1024 * 1024
        resource.setrlimit(resource.RLIMIT_CPU, (cfg.sandbox_timeout_s, cfg.sandbox_timeout_s))
        resource.setrlimit(resource.RLIMIT_AS, (mem, mem))
        resource.setrlimit(resource.RLIMIT_FSIZE, (50 * 2**20, 50 * 2**20))
    return apply


_UNSHARE_OK: bool | None = None


def unshare_disponible() -> bool:
    """¿Se puede crear un espacio de nombres de red sin ser root? (en Mint/Ubuntu suele ser que sí)."""
    global _UNSHARE_OK
    if _UNSHARE_OK is None:
        try:
            _UNSHARE_OK = bool(shutil.which("unshare")) and subprocess.run(
                ["unshare", "-Urn", "true"], capture_output=True, timeout=10).returncode == 0
        except (OSError, subprocess.TimeoutExpired):
            _UNSHARE_OK = False
    return _UNSHARE_OK


def run(cmd: list[str], cwd: Path, cfg: Config, extra_pythonpath: list[Path] | None = None,
        max_out: int = MAX_OUT) -> RunResult:
    pp = os.pathsep.join(str(p) for p in [cwd, *(extra_pythonpath or [])])
    env = {"PATH": "/usr/bin:/bin", "HOME": str(cwd), "PYTHONPATH": pp,
           "PYTHONDONTWRITEBYTECODE": "1", "LANG": "C.UTF-8"}  # sin tokens ni variables del usuario
    if cfg.use_bwrap and shutil.which("bwrap"):
        cmd = ["bwrap", "--ro-bind", "/usr", "/usr", "--ro-bind-try", "/lib", "/lib",
               "--ro-bind-try", "/lib64", "/lib64", "--ro-bind-try", "/bin", "/bin",
               "--bind", str(cwd.parent), str(cwd.parent), "--proc", "/proc", "--dev", "/dev",
               "--unshare-net", "--unshare-pid", "--chdir", str(cwd), *cmd]
    elif cfg.sin_red and unshare_disponible():
        # Solo red: el código no puede enviar nada a Internet, pero SÍ ve tus archivos (no es un aislamiento completo).
        # Se levanta «lo» si existe `ip`, para que las pruebas que usan 127.0.0.1 sigan funcionando.
        envoltura = ["sh", "-c", 'ip link set lo up 2>/dev/null; exec "$@"', "sh"] if shutil.which("ip") else ["--"]
        cmd = ["unshare", "-Urn", *envoltura, *cmd]
    t0 = time.time()
    # La salida va a archivos temporales: RLIMIT_FSIZE los acota (50 MB). Con tuberías, un programa que imprime sin
    # parar llenaba la memoria de este proceso antes de que venciera el tiempo.
    with tempfile.TemporaryFile() as fo, tempfile.TemporaryFile() as fe:
        proc = subprocess.Popen(cmd, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=fo, stderr=fe,
                                start_new_session=True, preexec_fn=_limits(cfg))
        timed_out = False
        try:
            proc.wait(timeout=cfg.sandbox_timeout_s)
        except subprocess.TimeoutExpired:
            timed_out = True
            try:
                os.killpg(proc.pid, signal.SIGKILL)  # mata también procesos hijos
            except ProcessLookupError:
                pass
            proc.wait()
        dur = round(time.time() - t0, 2)
        return RunResult(proc.returncode, timed_out, dur, _cola(fo, max_out), _cola(fe, MAX_OUT))


def _cola(f, n: int) -> str:
    """Últimos n caracteres (aprox.) del archivo, sin cargarlo entero."""
    f.seek(0, os.SEEK_END)
    tam = f.tell()
    f.seek(max(0, tam - n * 4))
    return f.read().decode("utf-8", errors="replace")[-n:]
