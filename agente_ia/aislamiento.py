"""Aislamiento VERIFICADO para ejecutar código que no es nuestro.

Principio: «sin aislamiento comprobado, no se ejecuta nada». No basta con que exista `bwrap` o con que el
kernel diga que soporta Landlock: cada nivel se prueba de verdad (un proceso hijo intenta leer un archivo ajeno,
leer el entorno del proceso padre y escribir fuera de su carpeta; solo si todo eso falla y puede escribir en su
carpeta, el nivel cuenta como disponible).

Niveles, por orden de preferencia:
  1. «landlock»: confinamiento del sistema de archivos por el kernel (Linux >= 5.13, sin root ni paquetes).
     Lectura solo de las carpetas del sistema y de Python; escritura solo en la carpeta de trabajo.
     No se ve ni $HOME, ni /tmp, ni /proc (donde está el entorno —con las claves— del agente).
     Con Landlock ABI >= 6 tampoco se pueden enviar señales a procesos de fuera.
  2. «bwrap»: bubblewrap (espacios de nombres de montaje y PID), solo si pasa la misma autoprueba.
  3. Ninguno -> `SinAislamiento`: el código NO se ejecuta.

Red y sockets: por defecto el código NO tiene red (ni Internet, ni 127.0.0.1, ni la red local) ni sockets Unix:
un filtro seccomp impide crear sockets. Solo si se pide expresamente (`cfg.sin_red = False`) se permiten sockets
IPv4/IPv6; los sockets Unix siguen bloqueados siempre. Cada propiedad se comprueba en la autoprueba.
"""
from __future__ import annotations

import ctypes
import os
import platform
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path


class SinAislamiento(RuntimeError):
    """No hay aislamiento verificado en este equipo: el código no se ejecuta."""


MENSAJE = ("NO SE EJECUTÓ: este equipo no ofrece un aislamiento verificado (Landlock del kernel >= 5.13 o "
           "bubblewrap funcionando). Por seguridad el código no se ejecuta sin él.")

# ---- Landlock (llamadas al sistema; números iguales en x86_64, arm64 y riscv64) ----
_SYS_CREATE, _SYS_ADD, _SYS_RESTRICT = 444, 445, 446
_ARQUITECTURAS = {"x86_64", "aarch64", "riscv64", "ppc64le", "s390x", "loongarch64"}
_FS_EXEC, _FS_WRITE, _FS_READ, _FS_READDIR = 1 << 0, 1 << 1, 1 << 2, 1 << 3
_FS_TODO_BASE = (1 << 13) - 1            # ABI 1: bits 0..12
_NET_BIND, _NET_CONNECT = 1, 2
_SCOPE_ABSTRACTO, _SCOPE_SENAL = 1, 2
_SOLO_ARCHIVO = _FS_EXEC | _FS_WRITE | _FS_READ | (1 << 14) | (1 << 15)   # derechos válidos sobre un archivo

# Carpetas del sistema que se pueden LEER (nunca escribir). No incluye /home, /root, /tmp, /var, /proc, /sys, /run.
_RO_SISTEMA = ["/usr", "/lib", "/lib32", "/lib64", "/bin", "/sbin", "/etc/alternatives", "/etc/ld.so.cache",
               "/etc/ld.so.conf", "/etc/ld.so.conf.d", "/etc/localtime", "/etc/resolv.conf", "/etc/hosts",
               "/etc/nsswitch.conf", "/etc/host.conf", "/etc/ssl/certs", "/etc/ca-certificates",
               "/dev/null", "/dev/zero", "/dev/urandom", "/dev/random"]
_RW_ARCHIVOS = ["/dev/null"]


def _abi() -> int:
    if platform.machine() not in _ARQUITECTURAS:
        return 0
    try:
        libc = ctypes.CDLL(None, use_errno=True)
        v = libc.syscall(_SYS_CREATE, None, 0, 1)     # LANDLOCK_CREATE_RULESET_VERSION
        return int(v) if v > 0 else 0
    except Exception:
        return 0


def _bajo(p: Path, hijo: Path) -> bool:
    try:
        hijo.relative_to(p)
        return True
    except ValueError:
        return False


def _rutas_permitidas(p: Path) -> bool:
    """Nunca se concede lectura de «/», del HOME, de sus ancestros, ni de /proc, /sys, /run, /tmp, /var."""
    p = Path(os.path.abspath(p))
    if str(p) == "/":
        return False
    home = Path(os.path.expanduser("~")).resolve()
    if p.resolve() == home or _bajo(p.resolve(), home):       # el propio HOME o un ancestro suyo
        return False
    return not any(_bajo(p, Path(x)) for x in ("/proc", "/sys", "/run", "/tmp", "/var", "/home", "/root"))


def rutas_de_python(cmd0: str | None = None) -> list[Path]:
    """Carpetas de solo lectura que el intérprete necesita (prefijos, site-packages, venv del comando)."""
    cand: list[str] = [sys.prefix, sys.base_prefix, sys.exec_prefix]
    try:
        import site
        cand += site.getsitepackages()
    except Exception:
        pass
    if cmd0:
        exe = shutil.which(cmd0) or cmd0
        if os.path.isabs(exe) and os.path.exists(exe):
            real = Path(exe).resolve()
            for e in (Path(exe), real):
                cfgv = e.parent.parent / "pyvenv.cfg"
                if cfgv.is_file():                        # venv: su carpeta y el Python base al que apunta
                    cand.append(str(e.parent.parent))
                    for ln in cfgv.read_text(errors="ignore").splitlines():
                        if ln.split("=")[0].strip() == "home":
                            cand.append(str(Path(ln.split("=", 1)[1].strip()).parent))
                else:
                    cand.append(str(e))            # solo el ejecutable, no su carpeta
            cand.append(str(real))
    out, vistos = [], set()
    for c in cand:
        p = Path(c)
        if c and p.exists() and c not in vistos and _rutas_permitidas(p):
            vistos.add(c)
            out.append(p)
    return out


def _preparar_landlock(cwd: Path, leer: list[Path], sin_red: bool, cmd0: str | None = None):
    """Devuelve (funcion_preexec, descripcion). Todo lo que se pueda calcular se hace en el padre."""
    abi = _abi()
    if abi < 1:
        raise SinAislamiento("Landlock no disponible")
    fs_manejado = _FS_TODO_BASE
    if abi >= 2:
        pass                                  # bit 13 (REFER) ya está en la base
    if abi >= 3:
        fs_manejado |= 1 << 14
    if abi >= 5:
        fs_manejado |= 1 << 15
    red = (_NET_BIND | _NET_CONNECT) if (sin_red and abi >= 4) else 0
    scope = (_SCOPE_ABSTRACTO | _SCOPE_SENAL) if abi >= 6 else 0
    ro = [(Path(p), False) for p in _RO_SISTEMA if os.path.exists(p)]
    ro += [(p, False) for p in leer if p.exists() and _rutas_permitidas(p)]
    ro += [(p, False) for p in rutas_de_python(cmd0)]
    rw = [(cwd.resolve(), True)] + [(Path(p), True) for p in _RW_ARCHIVOS if os.path.exists(p)]
    reglas = []
    for p, escribe in ro + rw:
        reglas.append((str(p), escribe))
    esc_lectura = _FS_EXEC | _FS_READ | _FS_READDIR
    esc_total = fs_manejado
    if abi >= 6:
        tam = 24
        attr = struct.pack("QQQ", fs_manejado, red, scope)
    elif abi >= 4:
        tam, attr = 16, struct.pack("QQ", fs_manejado, red)
    else:
        tam, attr = 8, struct.pack("Q", fs_manejado)

    def aplicar():
        libc = ctypes.CDLL(None, use_errno=True)

        def sc(n, *a):
            r = libc.syscall(n, *a)
            if r < 0:
                e = ctypes.get_errno()
                raise OSError(e, os.strerror(e))
            return r
        if libc.prctl(38, 1, 0, 0, 0) != 0:      # PR_SET_NO_NEW_PRIVS
            raise OSError("no_new_privs")
        buf = ctypes.create_string_buffer(attr, len(attr))
        fd = sc(_SYS_CREATE, buf, tam, 0)
        try:
            for ruta, escribe in reglas:
                try:
                    pfd = os.open(ruta, os.O_PATH | os.O_CLOEXEC)
                except OSError:
                    continue
                try:
                    es_dir = os.path.isdir(ruta)
                    derechos = esc_total if escribe else esc_lectura
                    if not es_dir:
                        derechos &= _SOLO_ARCHIVO
                        if not escribe:
                            derechos &= ~_FS_WRITE
                    derechos &= fs_manejado
                    regla = struct.pack("Qi", derechos, pfd)   # path_beneath: u64 + s32 (empaquetado)
                    rb = ctypes.create_string_buffer(regla, len(regla))
                    sc(_SYS_ADD, fd, 1, rb, 0)                 # LANDLOCK_RULE_PATH_BENEATH
                finally:
                    os.close(pfd)
            sc(_SYS_RESTRICT, fd, 0)
        finally:
            os.close(fd)
    return aplicar, f"landlock(abi={abi})"


# (AUDIT_ARCH, socket, setpgid, setsid)
_ARCH = {"x86_64": (0xC000003E, 41, 109, 112), "aarch64": (0xC00000B7, 198, 154, 157)}
_NR_IO_URING_SETUP = 425


def _preparar_seccomp(sin_red: bool):
    """Filtro seccomp: bloquea la creación de sockets (todos si `sin_red`; si no, solo los que no sean IPv4/IPv6),
    io_uring y el cambio de sesión/grupo de procesos (así todo lo que lance la tarea muere con ella). Si la arquitectura no está soportada: SinAislamiento."""
    m = platform.machine()
    if m not in _ARCH:
        raise SinAislamiento(f"seccomp no soportado en {m}")
    audit, nr_socket, nr_setpgid, nr_setsid = _ARCH[m]
    EPERM_RET = 0x00050000 | 1                      # SECCOMP_RET_ERRNO | EPERM
    ALLOW = 0x7FFF0000
    ins: list[tuple[int, int, int, int]] = []

    def i(code, jt, jf, k):
        ins.append((code, jt, jf, k))
    i(0x20, 0, 0, 4)                                # A = arch
    i(0x15, 1, 0, audit)                            # si es la nativa, salta el rechazo
    i(0x06, 0, 0, EPERM_RET)                        # otra arquitectura (p. ej. 32 bits): se niega todo
    i(0x20, 0, 0, 0)                                # A = nº de llamada
    for nr in (_NR_IO_URING_SETUP, nr_setpgid, nr_setsid):   # no puede salirse de su grupo de procesos
        i(0x15, 0, 1, nr)
        i(0x06, 0, 0, EPERM_RET)
    i(0x15, 1, 0, nr_socket)                        # si no es socket(): permitir
    i(0x06, 0, 0, ALLOW)
    if sin_red:
        i(0x06, 0, 0, EPERM_RET)                    # socket(): siempre negado
    else:
        i(0x20, 0, 0, 16)                           # A = dominio (arg0, 32 bits bajos)
        i(0x15, 2, 0, 2)                            # AF_INET -> permitir
        i(0x15, 1, 0, 10)                           # AF_INET6 -> permitir
        i(0x06, 0, 0, EPERM_RET)                    # el resto (AF_UNIX, NETLINK, PACKET…) negado
        i(0x06, 0, 0, ALLOW)
    prog = b"".join(struct.pack("HBBI", *x) for x in ins)

    def aplicar():
        libc = ctypes.CDLL(None, use_errno=True)
        buf = ctypes.create_string_buffer(prog, len(prog))

        class Fprog(ctypes.Structure):
            _fields_ = [("len", ctypes.c_ushort), ("filter", ctypes.c_void_p)]
        fp = Fprog(len(ins), ctypes.cast(buf, ctypes.c_void_p))
        if libc.prctl(38, 1, 0, 0, 0) != 0 or libc.prctl(22, 2, ctypes.byref(fp), 0, 0) != 0:
            e = ctypes.get_errno()
            raise OSError(e, "seccomp: " + os.strerror(e))
    return aplicar


def comando_bwrap(cmd: list[str], cwd: Path, leer: list[Path], sin_red: bool) -> list[str]:
    b = ["bwrap", "--die-with-parent", "--unshare-user", "--unshare-pid", "--unshare-ipc", "--unshare-uts",
         "--unshare-cgroup-try"]
    if sin_red:
        b.append("--unshare-net")
    b += ["--ro-bind", "/usr", "/usr"]
    for d in ("/bin", "/sbin", "/lib", "/lib32", "/lib64", "/etc/alternatives", "/etc/ld.so.cache",
              "/etc/ssl/certs", "/etc/resolv.conf", "/etc/hosts", "/etc/nsswitch.conf"):
        b += ["--ro-bind-try", d, d]
    for p in [*rutas_de_python(cmd[0] if cmd else None), *[x for x in leer if _rutas_permitidas(x)]]:
        if not str(p).startswith("/usr/"):
            b += ["--ro-bind-try", str(p), str(p)]
    return b + ["--dev", "/dev", "--tmpfs", "/tmp", "--bind", str(cwd), str(cwd), "--chdir", str(cwd), *cmd]


_AUTOPRUEBA = r"""
import os, socket, sys
canario, ruta_unix, puerto, sin_red = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4] == "1"
ppid_env = "/proc/%d/environ" % os.getppid()
def leer(p):
    try:
        open(p, "rb").read(1); return True
    except OSError:
        return False
def escribir(p):
    try:
        open(p, "wb").close(); return True
    except OSError:
        return False
def conecta(familia, destino):
    try:
        s = socket.socket(familia, socket.SOCK_STREAM); s.settimeout(2); s.connect(destino); s.close(); return True
    except OSError:
        return False
mal = []
if leer(canario): mal.append("lee archivos ajenos")
if leer(ppid_env): mal.append("lee el entorno del padre")
if escribir(os.path.join(os.path.dirname(canario), "fuera.txt")): mal.append("escribe fuera de su carpeta")
if not escribir("propio.txt"): mal.append("no puede escribir en su carpeta")
if conecta(socket.AF_UNIX, ruta_unix): mal.append("usa sockets Unix")
try:
    os.setsid(); mal.append("puede cambiar de sesión")
except OSError:
    pass
if sin_red:
    if conecta(socket.AF_INET, ("127.0.0.1", puerto)): mal.append("tiene red")
    try:
        socket.socket(socket.AF_INET, socket.SOCK_DGRAM); mal.append("puede crear sockets")
    except OSError:
        pass
print("OK" if not mal else "FALLO: " + ", ".join(mal))
"""

_CACHE: dict[tuple, str | None] = {}


def _ejecutar_nivel(nivel: str, cmd: list[str], cwd: Path, leer: list[Path], sin_red: bool, env: dict,
                    timeout: float, stdout) -> subprocess.CompletedProcess:
    pre = None
    if nivel == "landlock":
        ll, _ = _preparar_landlock(cwd, leer, sin_red, cmd[0] if cmd else None)
        sc = _preparar_seccomp(sin_red)

        def pre():
            ll()
            sc()
    elif nivel == "bwrap":
        cmd = comando_bwrap(cmd, cwd, leer, sin_red)
    return subprocess.run(cmd, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=stdout, stderr=subprocess.STDOUT,
                          timeout=timeout, preexec_fn=pre)


def verificar_nivel(nivel: str, sin_red: bool = True) -> bool:
    clave = (nivel, sin_red)
    if clave in _CACHE:
        return _CACHE[clave] == nivel
    ok = False
    if nivel == "bwrap" and not shutil.which("bwrap"):
        _CACHE[clave] = None
        return False
    import socket as _socket
    donde = tempfile.mkdtemp(prefix="aislamiento_")
    servidores = []
    try:
        canario = Path(donde) / "canario.txt"
        canario.write_text("secreto")
        os.chmod(canario, 0o600)
        trabajo = Path(tempfile.mkdtemp(dir=donde))
        ruta_unix = str(Path(donde) / "falso.sock")        # servidor falso: si el hijo llega a él, el aislamiento falla
        su = _socket.socket(_socket.AF_UNIX)
        su.bind(ruta_unix)
        su.listen(4)
        st = _socket.socket(_socket.AF_INET)
        st.bind(("127.0.0.1", 0))
        st.listen(4)
        servidores = [su, st]
        env = {"PATH": "/usr/bin:/bin", "HOME": str(trabajo), "TMPDIR": str(trabajo), "LANG": "C.UTF-8",
               "PYTHONDONTWRITEBYTECODE": "1"}
        with tempfile.TemporaryFile() as out:
            r = _ejecutar_nivel(nivel, [sys.executable, "-I", "-c", _AUTOPRUEBA, str(canario), ruta_unix,
                                        str(st.getsockname()[1]), "1" if sin_red else "0"], trabajo, [],
                                sin_red, env, 20, out)
            out.seek(0)
            ok = r.returncode == 0 and out.read().decode(errors="replace").strip().endswith("OK")
    except Exception:
        ok = False
    finally:
        for x in servidores:
            x.close()
        shutil.rmtree(donde, ignore_errors=True)
    _CACHE[clave] = nivel if ok else None
    return ok


def nivel_aislamiento(sin_red: bool = True) -> str | None:
    """Mejor nivel verificado en este equipo, o None."""
    for n in ("landlock", "bwrap"):
        if verificar_nivel(n, sin_red):
            return n
    return None


def aislamiento_disponible() -> bool:
    return nivel_aislamiento() is not None
