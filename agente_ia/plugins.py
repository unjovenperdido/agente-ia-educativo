"""Plugins de análisis estático: herramientas gratuitas y de código abierto, todas opcionales.

Cada plugin es una clase pequeña con tres cosas: cómo se llama (`cmd`), cómo se interpreta su salida
(`parse`) y qué módulo/binario necesita. Si la herramienta no está instalada se omite sin romper nada.
Para añadir una nueva, crea una subclase de `Tool` y agrégala a `TOOLS`.

SEGURIDAD: son herramientas *estáticas* (no ejecutan el código del repo), pero igualmente:
  - se lanzan desde una carpeta neutra y apuntando al repo por ruta absoluta, para que Python no
    pueda importar archivos del repo analizado (un `bandit.py` malicioso, por ejemplo);
  - pasan por el sandbox (tiempo, memoria y entorno mínimo).
"""
from __future__ import annotations

import dataclasses
import importlib.util
import json
import re
import shutil
import sys
import tempfile
from collections import Counter
from pathlib import Path

from config import Config
from aislamiento import SinAislamiento
from sandbox import run as sandbox_run

BIG = 30_000_000  # los informes JSON pueden ser grandes: no se truncan como la salida normal


def _json(text: str, default):
    """JSON de la salida de una herramienta, tolerando texto antes (avisos, logs). Si no hay JSON, error claro."""
    text = (text or "").strip()
    if not text:
        return default
    starts = [i for i in (text.find("{"), text.find("[")) if i >= 0]
    if not starts:
        raise ValueError(f"sin JSON en la salida ({len(text)} caracteres): {text[:60]!r}")
    return json.JSONDecoder().raw_decode(text[min(starts):])[0]


class Tool:
    name = ""
    module = ""      # módulo Python (se ejecuta con `python -m`)
    binary = ""      # o ejecutable suelto (p. ej. ruff instalado con pipx)
    what = ""        # para qué sirve (aparece en --doctor)
    ok_codes = (0,)  # códigos de salida que NO son un error de la herramienta

    def cmd(self, target: str) -> list[str]:
        raise NotImplementedError

    def parse(self, stdout: str, root: str) -> dict:
        """Devuelve {'total': int, 'resumen': str, 'alertas': {categoría: n}}."""
        raise NotImplementedError

    # ---- localización de la herramienta ----
    def launcher(self) -> tuple[list[str], list[Path]] | None:
        """(prefijo del comando, carpetas extra para PYTHONPATH) o None si no está instalada."""
        if self.module:
            spec = importlib.util.find_spec(self.module)
            if spec and spec.origin:
                origin = Path(spec.origin)
                site = origin.parent.parent if origin.name == "__init__.py" else origin.parent
                return [sys.executable, "-m", self.module], [site]
        exe = shutil.which(self.binary) if self.binary else None
        return ([exe], []) if exe else None

    def available(self) -> bool:
        return self.launcher() is not None


def _rel(path: str, root: str) -> str:
    return path[len(root):].lstrip("/") if path.startswith(root) else path


class Ruff(Tool):
    name, module, binary = "ruff", "ruff", "ruff"
    what = "linter rapidísimo: errores, imports sin usar, estilo"

    def cmd(self, target):
        return ["check", "--output-format", "json", "--no-cache", "--exit-zero", target]

    def parse(self, stdout, root):
        items = _json(stdout, [])
        codes = Counter(i.get("code") or "?" for i in items)
        top = ", ".join(f"{c} ×{n}" for c, n in codes.most_common(3))
        return {"total": len(items), "resumen": f"{len(items)} avisos" + (f" (más frecuentes: {top})" if top else ""),
                "alertas": dict(codes)}


class Bandit(Tool):
    name, module, binary = "bandit", "bandit", "bandit"
    what = "seguridad: eval, contraseñas fijas, inyección, subprocess inseguro"
    ok_codes = (0, 1)

    def cmd(self, target):
        return ["-r", target, "-f", "json", "-q", "--exit-zero"]

    def parse(self, stdout, root):
        data = _json(stdout, {})
        res = data.get("results", [])
        sev = Counter(r.get("issue_severity", "?") for r in res)
        tests = Counter(f"{r.get('test_id', '?')}" for r in res)
        top = ", ".join(f"{t} ×{n}" for t, n in tests.most_common(3))
        return {"total": len(res),
                "resumen": f"{len(res)} problemas (alta {sev.get('HIGH', 0)}, media {sev.get('MEDIUM', 0)}, baja {sev.get('LOW', 0)})"
                           + (f"; reglas: {top}" if top else ""),
                "alertas": {"alta": sev.get("HIGH", 0), "media": sev.get("MEDIUM", 0), "baja": sev.get("LOW", 0)}}


class Radon(Tool):
    name, module, binary = "radon", "radon", "radon"
    what = "complejidad ciclomática: funciones difíciles de mantener"

    def cmd(self, target):
        return ["cc", "-j", "-s", "-n", "C", target]  # solo bloques de rango C o peor

    def parse(self, stdout, root):
        data = _json(stdout, {})
        blocks = [(b.get("complexity", 0), b.get("name", "?"), _rel(f, root))
                  for f, bs in data.items() if isinstance(bs, list) for b in bs if isinstance(b, dict)]
        blocks.sort(reverse=True)
        worst = f"; la peor: {blocks[0][1]} ({blocks[0][2]}) con {blocks[0][0]}" if blocks else ""
        return {"total": len(blocks), "resumen": f"{len(blocks)} bloques complejos (rango C o peor){worst}",
                "alertas": {"max_complejidad": blocks[0][0] if blocks else 0}}


class Vulture(Tool):
    name, module, binary = "vulture", "vulture", "vulture"
    what = "código muerto: funciones, variables e imports sin usar"
    ok_codes = (0, 3)  # 3 = encontró código sin usar

    def cmd(self, target):
        return [target, "--min-confidence", "80"]

    def parse(self, stdout, root):
        lines = [l for l in (stdout or "").splitlines() if re.search(r":\d+: unused ", l)]
        kinds = Counter(re.search(r"unused (\w+)", l).group(1) for l in lines)
        top = ", ".join(f"{k} ×{n}" for k, n in kinds.most_common(3))
        return {"total": len(lines), "resumen": f"{len(lines)} elementos sin usar" + (f" ({top})" if top else ""),
                "alertas": dict(kinds)}


TOOLS: list[Tool] = [Ruff(), Bandit(), Radon(), Vulture()]


def run_tools(cfg: Config, root: Path, log, tools: list[Tool] | None = None) -> dict[str, dict]:
    """Ejecuta cada herramienta disponible sobre `root`. Un fallo de una herramienta nunca detiene el ciclo."""
    if not cfg.static_tools:
        return {}
    out: dict[str, dict] = {}
    scfg = dataclasses.replace(cfg, sandbox_timeout_s=cfg.static_timeout_s)
    target = str(root.resolve())
    for tool in (tools if tools is not None else TOOLS):
        launch = tool.launcher()
        if launch is None:
            continue
        prefix, extra = launch
        with tempfile.TemporaryDirectory(dir=cfg.sandbox_dir) as neutral:   # carpeta neutra y vacía
            try:
                res = sandbox_run(prefix + tool.cmd(target), Path(neutral), scfg, extra, max_out=BIG, leer=[root.resolve()])
            except SinAislamiento as e:
                out[tool.name] = {"error": str(e)}
                continue
        if res.timed_out:
            out[tool.name] = {"error": f"superó {cfg.static_timeout_s}s"}
        elif len(res.stdout) >= BIG:     # el sandbox conserva solo el final: un JSON cortado daría cifras falsas
            out[tool.name] = {"error": "salida demasiado grande"}
        elif res.returncode not in tool.ok_codes:
            out[tool.name] = {"error": f"salió con código {res.returncode}: {res.stderr.strip()[-120:]}"}
        else:
            try:
                out[tool.name] = tool.parse(res.stdout, target)
            except Exception as e:  # salida inesperada: se registra, no se propaga
                out[tool.name] = {"error": f"salida no interpretable ({type(e).__name__}: {str(e)[:100]})"}
        if "error" in out[tool.name]:
            log.warning("Plugin %s: %s", tool.name, out[tool.name]["error"])
    return out
