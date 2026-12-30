"""Ejecución acotada Y aislada: tiempo, memoria, tamaño de archivos, entorno mínimo, grupo de procesos y,
sobre todo, confinamiento del sistema de archivos (ver aislamiento.py).

Regla: SIN aislamiento verificado NO se ejecuta nada (se lanza SinAislamiento). El código ejecutado solo ve las
carpetas del sistema y de Python (lectura) y su carpeta de trabajo (lectura/escritura): no ve tu HOME, ni /tmp,
ni /proc (donde viven las claves del agente), ni puede escribir fuera de su carpeta.
No sustituye a una VM para código hostil.
"""
from __future__ import annotations

import os
import signal
import subprocess
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path

from aislamiento import (SinAislamiento, MENSAJE, _preparar_landlock, _preparar_seccomp, comando_bwrap,  # noqa: F401
                         nivel_aislamiento)
from config import Config

MAX_OUT = 4000


@dataclass
class RunResult:
    returncode: int
    timed_out: bool
    duration: float
    stdout: str
    stderr: str


def _procesos_del_usuario() -> int:
    """Procesos E HILOS del usuario (el kernel cuenta ambos contra RLIMIT_NPROC)."""
    uid, n = os.getuid(), 0
    try:
        for e in os.scandir("/proc"):
            if e.name.isdigit():
                try:
                    if e.stat().st_uid == uid:
                        n += max(1, len(os.listdir(f"{e.path}/task")))
                except OSError:
                    pass
    except OSError:
        pass
    return n


def _limits(cfg: Config):
    nproc = _procesos_del_usuario() + max(8, int(cfg.sandbox_max_procs))   # tope relativo a lo que ya corre

    def apply():
        import resource
        resource.setrlimit(resource.RLIMIT_NPROC, (nproc, nproc))
        mem = cfg.sandbox_mem_mb * 1024 * 1024
        resource.setrlimit(resource.RLIMIT_CPU, (cfg.sandbox_timeout_s, cfg.sandbox_timeout_s))
        resource.setrlimit(resource.RLIMIT_AS, (mem, mem))
        resource.setrlimit(resource.RLIMIT_FSIZE, (50 * 2**20, 50 * 2**20))
    return apply


def aislamiento(cfg: Config) -> str | None:
    """Nivel de aislamiento verificado disponible (para decidir antes de preparar un ciclo)."""
    return nivel_aislamiento(bool(cfg.sin_red))


def run(cmd: list[str], cwd: Path, cfg: Config, extra_pythonpath: list[Path] | None = None,
        max_out: int = MAX_OUT, leer: list[Path] | None = None) -> RunResult:
    """Ejecuta `cmd` aislado. `leer`: carpetas/archivos adicionales de SOLO lectura (p. ej. el repo analizado).
    Lanza SinAislamiento si el equipo no puede aislar: nunca ejecuta «a pelo»."""
    cwd = Path(cwd).resolve()
    nivel = aislamiento(cfg)
    if nivel is None:
        raise SinAislamiento(MENSAJE)
    ro = [Path(p) for p in (*(extra_pythonpath or []), *(leer or []))]
    pp = os.pathsep.join(str(p) for p in [cwd, *(extra_pythonpath or [])])
    env = {"PATH": "/usr/bin:/bin", "HOME": str(cwd), "TMPDIR": str(cwd), "PYTHONPATH": pp,
           "PYTHONDONTWRITEBYTECODE": "1", "LANG": "C.UTF-8"}  # sin tokens ni variables del usuario
    lim = _limits(cfg)
    if nivel == "bwrap":
        cmd = comando_bwrap(cmd, cwd, ro, bool(cfg.sin_red))
        pre = lim
    else:
        ll, _ = _preparar_landlock(cwd, ro, bool(cfg.sin_red), cmd[0] if cmd else None)
        sc = _preparar_seccomp(bool(cfg.sin_red))

        def pre():
            lim()
            ll()
            sc()                                  # lo último: ya con límites y confinamiento puestos
    t0 = time.time()
    # La salida va a archivos temporales: RLIMIT_FSIZE los acota (50 MB). Con tuberías, un programa que imprime sin
    # parar llenaba la memoria de este proceso antes de que venciera el tiempo.
    with tempfile.TemporaryFile() as fo, tempfile.TemporaryFile() as fe:
        try:
            proc = subprocess.Popen(cmd, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=fo, stderr=fe,
                                    start_new_session=True, preexec_fn=pre)
        except subprocess.SubprocessError as e:   # no se pudo aplicar el aislamiento: NO se ejecutó nada
            raise SinAislamiento(f"{MENSAJE} ({e})") from e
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
        try:
            os.killpg(proc.pid, signal.SIGKILL)      # al terminar no queda nada de la tarea
        except ProcessLookupError:
            pass
        dur = round(time.time() - t0, 2)
        return RunResult(proc.returncode, timed_out, dur, _cola(fo, max_out), _cola(fe, MAX_OUT))


def _cola(f, n: int) -> str:
    """Últimos n caracteres (aprox.) del archivo, sin cargarlo entero."""
    f.seek(0, os.SEEK_END)
    tam = f.tell()
    f.seek(max(0, tam - n * 4))
    return f.read().decode("utf-8", errors="replace")[-n:]
