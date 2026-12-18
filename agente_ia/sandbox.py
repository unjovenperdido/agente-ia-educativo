"""Ejecución acotada: tiempo, memoria, tamaño de archivos, entorno mínimo y grupo de procesos.

IMPORTANTE: esto reduce riesgos pero NO es un aislamiento total. Para código realmente
desconocido usa además una VM, Docker (--network none) o bubblewrap (use_bwrap=True).
"""
from __future__ import annotations

import os
import shutil
import signal
import subprocess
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
    t0 = time.time()
    proc = subprocess.Popen(cmd, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, text=True, start_new_session=True,
                            preexec_fn=_limits(cfg))
    timed_out = False
    try:
        out, err = proc.communicate(timeout=cfg.sandbox_timeout_s)
    except subprocess.TimeoutExpired:
        timed_out = True
        os.killpg(proc.pid, signal.SIGKILL)  # mata también procesos hijos
        out, err = proc.communicate()
    return RunResult(proc.returncode, timed_out, round(time.time() - t0, 2), (out or "")[-max_out:],
                     (err or "")[-MAX_OUT:])
