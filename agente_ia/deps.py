"""Entorno virtual por repo (opcional) con las dependencias que el propio repo declara.

Motivo: en las ejecuciones reales casi todos los fallos de pruebas eran de importación de librerías de
terceros (django, twisted, typer, numpy...), porque solo se leían algunos formatos de declaración.

Dónde busca (en la raíz y un nivel de subcarpetas, p. ej. backend/):
    pyproject.toml  [project], [dependency-groups], [tool.poetry]    setup.cfg    setup.py (solo literales)
    tox.ini         requirements*.txt  y  requirements/{base,test,dev...}.txt

Qué se instala:  las dependencias declaradas (+ pytest y setuptools<81). NUNCA el proyecto en sí.
Seguridad:       solo wheels (--only-binary, no se ejecuta ningún setup.py); setup.py se lee con `ast`
                 (no se ejecuta); se descartan líneas con opciones (-e, --index-url...), URLs, rutas y el
                 propio nombre del proyecto (evita instalar un paquete homónimo de PyPI); tope de
                 dependencias y de tiempo.
"""
from __future__ import annotations

import ast
import configparser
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
MAX_DEPS = 50
EXTRA_TOOLS = ["pytest", "setuptools<81"]    # setuptools<81: muchos repos antiguos aún importan pkg_resources
SKIP_DIRS = {"node_modules", "docs", "doc", "examples", "example", ".git", "venv", ".venv", "build", "dist",
             "tests", "test", "site-packages", "__pycache__"}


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


def _clean_all(items) -> list[str]:
    return [c for r in items if isinstance(r, str) and (c := clean_requirement(r))]


def _read_requirements_file(path: Path) -> list[str]:
    try:
        return _clean_all(path.read_text(errors="ignore").splitlines())
    except OSError:
        return []


# ---------------------------------------------------------------- lectores por formato
def _poetry(tool: dict) -> tuple[str | None, list[str]]:
    """Poetry declara dependencias como tabla {nombre: versión | {version, extras, optional, git...}}.
    Las versiones de Poetry (^1.2, ~1.2) no son PEP 440: se instala el nombre (+extras) sin versión."""
    poetry = tool.get("poetry") or {}

    def from_table(table) -> list[str]:
        out = []
        for name, spec in (table or {}).items():
            if _norm(name) == "python":
                continue
            extras = ""
            if isinstance(spec, dict):
                if spec.get("optional") or any(k in spec for k in ("git", "path", "url")):
                    continue
                if spec.get("extras"):
                    extras = "[" + ",".join(str(e) for e in spec["extras"]) + "]"
            elif isinstance(spec, list):      # varias variantes por versión de Python: solo el nombre
                pass
            c = clean_requirement(f"{name}{extras}")
            if c:
                out.append(c)
        return out

    reqs = from_table(poetry.get("dependencies"))
    reqs += from_table(poetry.get("dev-dependencies"))
    for group, body in (poetry.get("group") or {}).items():
        if group.lower() in GROUPS and isinstance(body, dict):
            reqs += from_table(body.get("dependencies"))
    return poetry.get("name"), reqs


def _pyproject(path: Path) -> tuple[str | None, list[str]]:
    """(nombre del proyecto, dependencias en orden: primero las de ejecución, luego test/dev)."""
    if tomllib is None:
        return None, []
    try:
        data = tomllib.loads(path.read_text(errors="ignore"))
    except Exception:
        return None, []
    proj = data.get("project", {})
    reqs = list(proj.get("dependencies", []))
    for group, items in (proj.get("optional-dependencies") or {}).items():
        if group.lower() in GROUPS:
            reqs += items
    for group, items in (data.get("dependency-groups") or {}).items():   # PEP 735
        if group.lower() in GROUPS:
            reqs += items                                                  # ignora {"include-group": ...}
    name, poetry_reqs = _poetry(data.get("tool") or {})
    return proj.get("name") or name, _clean_all(reqs) + poetry_reqs


def _multiline(value: str | None) -> list[str]:
    return [l.strip() for l in (value or "").splitlines() if l.strip()]


def _setup_cfg(path: Path) -> tuple[str | None, list[str]]:
    cp = configparser.ConfigParser(interpolation=None)
    try:
        cp.read_string(path.read_text(errors="ignore"))
    except (configparser.Error, OSError):
        return None, []
    reqs = _multiline(cp.get("options", "install_requires", fallback=""))
    reqs += _multiline(cp.get("options", "tests_require", fallback=""))
    if cp.has_section("options.extras_require"):
        for group in cp["options.extras_require"]:
            if group.lower() in GROUPS:
                reqs += _multiline(cp.get("options.extras_require", group))
    return cp.get("metadata", "name", fallback=None), _clean_all(reqs)


def _setup_py(path: Path) -> tuple[str | None, list[str]]:
    """Lee los argumentos literales de setup(...) con `ast`. No ejecuta el archivo."""
    try:
        tree = ast.parse(path.read_text(errors="ignore"))
    except (SyntaxError, OSError, ValueError):
        return None, []
    name, reqs = None, []
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Call) and getattr(node.func, "id", getattr(node.func, "attr", "")) == "setup"):
            continue
        for kw in node.keywords:
            try:
                val = ast.literal_eval(kw.value)
            except (ValueError, SyntaxError, TypeError, MemoryError, RecursionError):
                continue
            if kw.arg == "name" and isinstance(val, str):
                name = val
            elif kw.arg in ("install_requires", "tests_require") and isinstance(val, (list, tuple)):
                reqs += list(val)
            elif kw.arg == "extras_require" and isinstance(val, dict):
                for group, items in val.items():
                    if str(group).lower() in GROUPS and isinstance(items, (list, tuple)):
                        reqs += list(items)
    return name, _clean_all(reqs)


def _tox(path: Path) -> list[str]:
    cp = configparser.RawConfigParser()
    try:
        cp.read_string(path.read_text(errors="ignore"))
    except (configparser.Error, OSError):
        return []
    reqs: list[str] = []
    for section in cp.sections():
        if section.startswith("testenv"):
            reqs += _multiline(cp.get(section, "deps", fallback=""))
    return _clean_all(reqs)       # las líneas con {sustituciones} o -r se descartan


# ---------------------------------------------------------------- búsqueda
def find_requirements(root: Path) -> tuple[list[str], list[Path]]:
    """(dependencias seguras sin duplicar, carpetas donde se encontraron). Busca en la raíz y un nivel más."""
    dirs = [root] + sorted(d for d in root.iterdir() if d.is_dir() and not d.is_symlink()
                           and not d.name.startswith(".") and d.name not in SKIP_DIRS)[:30]
    reqs: list[str] = []
    found: list[Path] = []
    own: set[str] = set()
    for d in dirs:
        got: list[str] = []
        for fname, reader in (("pyproject.toml", _pyproject), ("setup.cfg", _setup_cfg), ("setup.py", _setup_py)):
            p = d / fname
            if p.is_file() and not p.is_symlink():
                name, deps = reader(p)
                if name:
                    own.add(_norm(name))
                got += deps
        for f in sorted(d.glob("requirements*.txt")) + sorted(d.glob("*-requirements.txt")):
            if "doc" not in f.name and f.is_file() and not f.is_symlink():
                got += _read_requirements_file(f)
        req_dir = d / "requirements"
        if req_dir.is_dir() and not req_dir.is_symlink():
            for f in sorted(req_dir.glob("*.txt")):
                if f.stem.lower() in REQ_DIR_OK and f.is_file() and not f.is_symlink():
                    got += _read_requirements_file(f)
        tox = d / "tox.ini"
        if tox.is_file() and not tox.is_symlink():
            got += _tox(tox)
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


def import_roots(root: Path, found: list[Path], limit: int = 8, max_depth: int = 3) -> list[Path]:
    """Carpetas para PYTHONPATH donde viven los paquetes del repo: la regla habitual es "un directorio que
    contiene un paquete (con __init__.py) cuyo padre no es un paquete". Cubre src/, backend/,
    bindings/python/, lib/... Siempre rápido y sin ejecutar nada."""
    roots: list[Path] = []

    def add(p: Path):
        if p != root and p not in roots and len(roots) < limit:
            roots.append(p)

    for d in found:
        add(d)
        if (d / "src").is_dir():
            add(d / "src")
    queue = [(root, 0)]
    while queue and len(roots) < limit:
        d, depth = queue.pop(0)
        try:
            subs = sorted(x for x in d.iterdir() if x.is_dir() and not x.is_symlink()
                          and not x.name.startswith(".") and x.name not in SKIP_DIRS)
        except OSError:
            continue
        for s in subs:
            if (s / "__init__.py").exists():
                if not (d / "__init__.py").exists():
                    add(d)
            elif depth < max_depth:
                queue.append((s, depth + 1))
    return roots


def own_names(root: Path) -> list[str]:
    """Nombres de distribución que declara el propio repo (sin ejecutar nada)."""
    names: list[str] = []
    dirs = [root] + sorted(d for d in root.iterdir() if d.is_dir() and not d.is_symlink()
                           and not d.name.startswith(".") and d.name not in SKIP_DIRS)[:30]
    for d in dirs:
        for fname, reader in (("pyproject.toml", _pyproject), ("setup.cfg", _setup_cfg), ("setup.py", _setup_py)):
            p = d / fname
            if p.is_file() and not p.is_symlink():
                name, _ = reader(p)
                if name and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,80}", name) and name not in names:
                    names.append(name)
    return names[:5]


def fake_metadata(root: Path, dest: Path) -> list[Path]:
    """Metadatos mínimos (dist-info) del propio repo: así `importlib.metadata.version("pkg")` no falla
    aunque el paquete no esté instalado. Es solo un archivo de texto; no se ejecuta código del repo."""
    names = own_names(root)
    for n in names:
        d = dest / f"{re.sub(r'[-_.]+', '_', n)}-0.0.0.dist-info"
        d.mkdir(parents=True, exist_ok=True)
        (d / "METADATA").write_text(f"Metadata-Version: 2.1\nName: {n}\nVersion: 0.0.0\n")
    return [dest] if names else []


def _site_packages(venv: Path) -> Path | None:
    for d in sorted((venv / "lib").glob("python3*/site-packages")):
        return d
    return None


def _pip(venv: Path, args: list[str], timeout: int, env: dict) -> bool:
    """Instala solo ruedas (sin compilar) usando el pip del intérprete base y escribiendo en el venv.
    El Python del venv NO se arranca aquí: nada de lo instalado se ejecuta durante la instalación."""
    sp = _site_packages(venv)
    if sp is None:
        return False
    try:
        r = subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--disable-pip-version-check", "--no-input",
                            "--only-binary=:all:", "--no-compile", "--target", str(sp), "--upgrade", *args],
                           capture_output=True, timeout=timeout, env=env)
        return r.returncode == 0
    except subprocess.TimeoutExpired:
        return False


def prepare_python(cfg: Config, root: Path, log) -> tuple[str, list[Path]]:
    """(intérprete a usar, carpetas extra de PYTHONPATH). Con install_deps crea un venv con las dependencias."""
    reqs, found = find_requirements(root)
    extra = import_roots(root, found)
    try:
        extra += fake_metadata(root, root.parent / "_meta")
    except OSError:
        pass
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
    wanted = reqs + EXTRA_TOOLS
    if _pip(venv, wanted, 300, env):
        log.info("Dependencias instaladas: %d", len(wanted))
        return py, extra
    # Una dependencia sin wheel o inalcanzable hunde el lote entero: se reintenta una a una (con presupuesto)
    ok, deadline = 0, time.time() + 240
    for r in wanted:
        if time.time() > deadline:
            break
        ok += _pip(venv, [r], 60, env)
    log.warning("Instalación por lotes fallida; una a una: %d de %d", ok, len(wanted))
    return (py if ok else sys.executable), extra
