"""Entorno virtual por repo (opcional) con las dependencias que el propio repo declara.

Motivo: en la primera ejecución real casi todos los fallos eran de importación, porque solo se leía
`requirements.txt` de la raíz y la mayoría de repos modernos usan `pyproject.toml` o tienen `backend/`.

Qué se instala:  las dependencias declaradas (requirements*.txt, [project].dependencies,
                 extras/grupos de test y dev) + pytest. NUNCA el proyecto en sí.
Seguridad:       solo wheels (--only-binary, no se ejecuta ningún setup.py); se descartan líneas con
                 opciones (-e, --index-url...), URLs, rutas y el propio nombre del proyecto (evita
                 instalar un paquete homónimo de PyPI); tope de dependencias y de tiempo.
"""
from __future__ import annotations

import re
import subprocess
import sys
import time
from pathlib import Path

from config import Config

try:
    import tomllib  # Python 3.11+
except ImportError:  # pragma: no cover
    tomllib = None

SAFE = re.compile(
    r"^[A-Za-z0-9][A-Za-z0-9._-]*(\[[A-Za-z0-9,._-]+\])?\s*"
    r"(?:(?:===|==|!=|<=|>=|~=|<|>)\s*[A-Za-z0-9.*+!_-]+\s*,?\s*)*"
    r"(?:;\s*[A-Za-z0-9_.'\" <>=!~(),*-]+)?$")   # condiciones de entorno: solo los caracteres de su sintaxis
GROUPS = {"test", "tests", "testing", "dev", "develop", "development"}
REQ_DIR_OK = {"base", "common", "main", "prod", "production", "test", "tests", "testing", "dev", "development"}
MAX_DEPS = 40
SKIP_DIRS = {"node_modules", "docs", "doc", "examples", "example", ".git", "venv", ".venv", "build", "dist"}


def _norm(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def _req_name(req: str) -> str:
    return _norm(re.split(r"[\[<>=!~;\s]", req, maxsplit=1)[0])


def clean_requirement(line: str) -> str | None:
    """Devuelve la línea si es una dependencia simple y segura de instalar; si no, None."""
    line = re.split(r"\s#", line, maxsplit=1)[0].strip()
    head = line.split(";")[0]
    if (not line or line.startswith(("-", "#")) or "://" in line or " @ " in line or "@" in head
            or "/" in head or "\\" in head):
        return None
    return line if SAFE.match(line) else None


def _read_requirements_file(path: Path) -> list[str]:
    try:
        return [c for l in path.read_text(errors="ignore").splitlines() if (c := clean_requirement(l))]
    except OSError:
        return []


def _pyproject(path: Path) -> tuple[str | None, list[str]]:
    """(nombre del proyecto, dependencias en orden: primero las de ejecución, luego test/dev)."""
    if tomllib is None:
        return None, []
    try:
        data = tomllib.loads(path.read_text(errors="ignore"))
    except Exception:
        return None, []
    proj = data.get("project", {})
    reqs = [r for r in proj.get("dependencies", []) if isinstance(r, str)]
    for group, items in (proj.get("optional-dependencies") or {}).items():
        if group.lower() in GROUPS:
            reqs += [r for r in items if isinstance(r, str)]
    for group, items in (data.get("dependency-groups") or {}).items():   # PEP 735
        if group.lower() in GROUPS:
            reqs += [r for r in items if isinstance(r, str)]   # ignora {"include-group": ...}
    return proj.get("name"), [c for r in reqs if (c := clean_requirement(r))]


def find_requirements(root: Path) -> tuple[list[str], list[Path]]:
    """(dependencias seguras sin duplicar, carpetas donde se encontraron). Busca en la raíz y un nivel más."""
    dirs = [root] + sorted(d for d in root.iterdir() if d.is_dir() and not d.name.startswith(".")
                           and d.name not in SKIP_DIRS)[:30]
    reqs: list[str] = []
    found: list[Path] = []
    own: set[str] = set()
    for d in dirs:
        got: list[str] = []
        pp = d / "pyproject.toml"
        if pp.is_file():
            name, deps = _pyproject(pp)
            if name:
                own.add(_norm(name))
            got += deps
        for f in sorted(d.glob("requirements*.txt")) + sorted(d.glob("*-requirements.txt")):
            if "doc" not in f.name:
                got += _read_requirements_file(f)
        for f in sorted((d / "requirements").glob("*.txt")) if (d / "requirements").is_dir() else []:
            if f.stem.lower() in REQ_DIR_OK:
                got += _read_requirements_file(f)
        if got:
            reqs += got
            found.append(d)
    seen, out = set(), []
    for r in reqs:
        n = _req_name(r)
        if n in seen or n in own:
            continue
        seen.add(n)
        out.append(r)
    return out[:MAX_DEPS], found


def _src_paths(root: Path, found: list[Path]) -> list[Path]:
    """Carpetas para PYTHONPATH: soporta diseños `src/` y monorepos (`backend/`)."""
    out: list[Path] = []
    for d in [root, *found]:
        for p in (d, d / "src"):
            if p.is_dir() and p != root and p not in out:
                out.append(p)
    return out


def _pip(py: str, args: list[str], timeout: int, env: dict) -> bool:
    try:
        r = subprocess.run([py, "-m", "pip", "install", "-q", "--disable-pip-version-check", "--no-input",
                            "--only-binary=:all:", *args], capture_output=True, timeout=timeout, env=env)
        return r.returncode == 0
    except subprocess.TimeoutExpired:
        return False


def prepare_python(cfg: Config, root: Path, log) -> tuple[str, list[Path]]:
    """(intérprete a usar, carpetas extra de PYTHONPATH). Con install_deps crea un venv con las dependencias."""
    reqs, found = find_requirements(root)
    extra = _src_paths(root, found)
    if not cfg.install_deps or not reqs:
        return sys.executable, extra
    venv = root.parent / "venv"
    env = {"PATH": "/usr/bin:/bin", "HOME": str(root.parent), "PIP_NO_INPUT": "1"}
    try:
        subprocess.run([sys.executable, "-m", "venv", str(venv)], check=True, timeout=120,
                       capture_output=True, env=env)
    except Exception as e:
        log.warning("No se pudo crear el venv (%s); se usa el intérprete base", type(e).__name__)
        return sys.executable, extra
    py = str(venv / "bin" / "python")
    wanted = reqs + ["pytest"]
    if _pip(py, wanted, 300, env):
        log.info("Dependencias instaladas: %d", len(wanted))
        return py, extra
    # Una dependencia sin wheel o inalcanzable hunde el lote entero: se reintenta una a una (con presupuesto)
    ok, deadline = 0, time.time() + 240
    for r in wanted:
        if time.time() > deadline:
            break
        ok += _pip(py, [r], 60, env)
    log.warning("Instalación por lotes fallida; una a una: %d de %d", ok, len(wanted))
    return (py if ok else sys.executable), extra
