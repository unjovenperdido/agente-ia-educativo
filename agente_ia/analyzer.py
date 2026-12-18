"""Análisis estático educativo: qué patrones usa un repo y qué malas prácticas contiene."""
from __future__ import annotations

import ast
from collections import Counter
from pathlib import Path

MAX_FILES, MAX_BYTES = 200, 500_000


def analyze_repo(root: Path) -> dict:
    stats = Counter()
    imports: Counter = Counter()
    patterns: set[str] = set()
    smells: Counter = Counter()
    typed_funcs = documented = 0
    files = [p for p in root.rglob("*.py") if p.is_file() and p.stat().st_size < MAX_BYTES][:MAX_FILES]  # is_file: ignora symlinks rotos

    for path in files:
        try:
            tree = ast.parse(path.read_text(errors="ignore"))
        except SyntaxError:
            smells["archivo con error de sintaxis"] += 1
            continue
        stats["archivos_py"] += 1
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                stats["funciones"] += 1
                typed_funcs += bool(node.returns or any(a.annotation for a in node.args.args))
                documented += bool(ast.get_docstring(node))
                if isinstance(node, ast.AsyncFunctionDef):
                    patterns.add("asyncio / funciones async")
                for d in node.args.defaults:
                    if isinstance(d, (ast.List, ast.Dict, ast.Set)):
                        smells["argumento mutable por defecto (def f(x=[]))"] += 1
            elif isinstance(node, ast.ClassDef):
                stats["clases"] += 1
            elif isinstance(node, ast.Import):
                for a in node.names:
                    imports[a.name.split(".")[0]] += 1
            elif isinstance(node, ast.ImportFrom) and node.module:
                imports[node.module.split(".")[0]] += 1
            elif isinstance(node, ast.ExceptHandler) and node.type is None:
                smells["except: sin tipo (oculta errores)"] += 1
            elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("eval", "exec"):
                smells["uso de eval/exec (riesgo de seguridad)"] += 1

    for mod, label in {"argparse": "CLI con argparse", "click": "CLI con click", "dataclasses": "dataclasses",
                       "pytest": "pruebas con pytest", "unittest": "pruebas con unittest",
                       "requests": "cliente HTTP con requests", "logging": "logging estructurado"}.items():
        if mod in imports:
            patterns.add(label)

    readme = next((p for p in root.glob("README*")), None)
    has_tests = any(root.rglob("test*.py")) or any(root.rglob("*_test.py"))
    n = max(stats["funciones"], 1)
    quality = round(100 * (0.3 * (typed_funcs / n) + 0.3 * (documented / n)
                           + 0.2 * bool(readme) + 0.2 * has_tests), 1)
    return {"stats": dict(stats), "top_imports": imports.most_common(8), "patrones": sorted(patterns),
            "malas_practicas": dict(smells), "tiene_readme": bool(readme), "tiene_tests": has_tests,
            "calidad": quality}


def local_module_names(root: Path, limit: int = 5000) -> set[str]:
    """Nombres de carpetas y de archivos .py del repo a cualquier profundidad (para no confundir módulos
    propios con librerías externas: src/, backend/app/, etc.)."""
    names: set[str] = set()
    for i, p in enumerate(root.rglob("*")):
        if i >= limit:
            break
        if p.is_dir():
            names.add(p.name)
        elif p.suffix == ".py":
            names.add(p.stem)
    return names
