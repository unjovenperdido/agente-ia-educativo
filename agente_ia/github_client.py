"""Cliente de GitHub con control de límites + modo simulación sin red."""
from __future__ import annotations

import json
import random
import shutil
import subprocess
import time
import urllib.parse
import urllib.request
import zlib
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError

from config import Config


# Cada vez que se recorren las 10 páginas de un tema se cambia el orden, para ver repositorios distintos
ORDENES = ("stars", "updated", "forks")


class GitHubClient:
    def __init__(self, cfg: Config, log):
        self.cfg, self.log = cfg, log
        self.api_calls = 0  # peticiones de búsqueda en esta sesión (métrica de eficiencia)

    # ------------------------------------------------------------------ búsqueda
    def search(self, topic: str, page: int = 1, orden: str = "stars") -> list[dict]:
        self.api_calls += 1
        return self._sim_search(topic, page) if self.cfg.simulate else self._real_search(topic, page, orden)

    def _real_search(self, topic: str, page: int, orden: str = "stars") -> list[dict]:
        since = (datetime.now(timezone.utc) - timedelta(days=self.cfg.max_age_days)).strftime("%Y-%m-%d")
        q = f"{topic} stars:>={self.cfg.min_stars} pushed:>{since} archived:false"
        url = ("https://api.github.com/search/repositories?" +
               urllib.parse.urlencode({"q": q, "sort": orden if orden in ORDENES else "stars", "order": "desc", "per_page": 20, "page": page}))
        headers = {"Accept": "application/vnd.github+json", "User-Agent": "agente-educativo"}
        if self.cfg.github_token:
            headers["Authorization"] = f"Bearer {self.cfg.github_token}"
        got = self._get(url, headers)
        if got is None:
            return []
        data, remaining, reset = got
        if remaining <= 1:  # presupuesto agotado: espera al reinicio de la ventana (con tope)
            wait = min(max(reset - time.time(), 5), self.cfg.max_rate_wait_s)
            self.log.warning("Límite de GitHub casi agotado; esperando %.0fs", wait)
            time.sleep(wait)

        return [{
            "full_name": it["full_name"], "topic": topic, "stars": it["stargazers_count"],
            "pushed_at": it["pushed_at"], "license": (it.get("license") or {}).get("spdx_id"),
            "size_kb": it["size"], "description": it.get("description") or "",
            "clone_url": it["clone_url"],
        } for it in data.get("items", [])]

    def _get(self, url: str, headers: dict):
        """GET con reintentos y espera exponencial. Devuelve (json, restantes, reinicio) o None."""
        for attempt in range(self.cfg.http_retries):
            backoff = 2 ** attempt * 2
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as resp:
                    return (json.load(resp), int(resp.headers.get("X-RateLimit-Remaining", "1")),
                            int(resp.headers.get("X-RateLimit-Reset", "0")))
            except HTTPError as e:
                if e.code in (403, 429):  # límite de peticiones
                    reset = int(e.headers.get("X-RateLimit-Reset", "0") or 0)
                    backoff = min(max(reset - time.time(), 60), self.cfg.max_rate_wait_s)
                    self.log.warning("GitHub limitó las peticiones (%s). Espera de %.0fs", e.code, backoff)
                elif e.code >= 500:
                    self.log.warning("GitHub devolvió %s; reintento %d", e.code, attempt + 1)
                else:
                    self.log.error("Error HTTP %s en búsqueda; no se reintenta", e.code)
                    return None
            except (URLError, TimeoutError, OSError) as e:
                self.log.warning("Fallo de red (%s); reintento %d", e, attempt + 1)
            if attempt < self.cfg.http_retries - 1:
                time.sleep(backoff)
        self.log.error("Búsqueda abandonada tras %d intentos", self.cfg.http_retries)
        return None

    def _sim_search(self, topic: str, page: int) -> list[dict]:
        rng = random.Random(zlib.crc32(f"{topic}|{page}".encode()))
        slug = topic.split()[0]
        out = []
        for i in range(8):
            out.append({
                "full_name": f"sim-org{page}{i}/{slug}-lab-{page}{i}-{zlib.crc32(topic.encode()) % 997}", "topic": topic,
                "stars": int(10 ** rng.uniform(2.0, 4.8)),
                "pushed_at": (datetime.now(timezone.utc) - timedelta(days=rng.randint(1, 500))).isoformat(),
                "license": rng.choice(["MIT", "Apache-2.0", "GPL-3.0", None, "Proprietary"]),
                "size_kb": rng.randint(50, 80_000), "description": f"Demo de {topic} número {i}",
                "clone_url": "",
            })
        return out

    # ------------------------------------------------------------------ descarga
    def fetch(self, repo, dest: Path) -> None:
        """Descarga superficial (sin historial) y elimina .git para ahorrar disco."""
        if dest.exists():
            shutil.rmtree(dest)
        if self.cfg.simulate:
            return self._sim_fetch(repo["full_name"], dest)
        url = f"https://github.com/{repo['full_name']}.git"
        subprocess.run(["git", "clone", "--depth", "1", "--quiet", url, str(dest)],
                       check=True, timeout=180, env={"GIT_TERMINAL_PROMPT": "0", "PATH": "/usr/bin:/bin", "HOME": "/tmp"})
        shutil.rmtree(dest / ".git", ignore_errors=True)

    def _sim_fetch(self, name: str, dest: Path) -> None:
        """Genera un mini-proyecto con un defecto distinto según el repo."""
        kind = zlib.crc32(name.encode()) % 4
        (dest / "pkg").mkdir(parents=True)
        (dest / "tests").mkdir()
        (dest / "README.md").write_text(f"# {name}\n\nProyecto de demostración.\n" * (kind + 1))
        (dest / "pkg" / "__init__.py").write_text("")
        core = {
            0: 'def suma(a: int, b: int) -> int:\n    """Suma dos enteros."""\n    return a + b\n',
            1: 'def suma(a, b):\n    return a + b + 1  # bug intencional\n',
            2: 'import paquete_inexistente_xyz\n\ndef suma(a, b):\n    return a + b\n',
            3: 'def suma(a, items=[]):\n    try:\n        items.append(a)\n        return sum(items)\n    except:\n        return 0\n',
        }[kind]
        (dest / "pkg" / "core.py").write_text(core)
        (dest / "tests" / "__init__.py").write_text("")
        (dest / "tests" / "test_core.py").write_text(
            "import unittest\nfrom pkg.core import suma\n\n"
            "class T(unittest.TestCase):\n    def test_suma(self):\n        self.assertEqual(suma(2, 3), 5)\n\n"
            "if __name__ == '__main__':\n    unittest.main()\n")
