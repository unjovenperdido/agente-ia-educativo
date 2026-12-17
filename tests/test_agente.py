"""Pruebas del propio agente: persistencia, sandbox, reintentos y ciclo completo en simulación."""
import logging
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from urllib.error import URLError

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "agente_ia"))

import agent  # noqa: E402
from analyzer import analyze_repo  # noqa: E402
from config import Config  # noqa: E402
from db import DB  # noqa: E402
from github_client import GitHubClient  # noqa: E402
from sandbox import run as sandbox_run  # noqa: E402
from scoring import passes_hard_filters, score_repo  # noqa: E402

LOG = logging.getLogger("test")


def make_cfg(tmp: str, **kw) -> Config:
    cfg = Config(base_dir=Path(tmp), simulate=True, cycle_sleep_s=0, **kw)
    cfg.ensure_dirs()
    return cfg


class TestPersistencia(unittest.TestCase):
    def test_recover_reencola_repos_interrumpidos(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp)
            db = DB(cfg.db_path)
            r = {"full_name": "a/b", "topic": "t", "stars": 500, "pushed_at": "2026-01-01T00:00:00+00:00",
                 "license": "MIT", "size_kb": 10, "description": "x"}
            db.add_repo(r, 50.0)
            db.set_status("a/b", "working")
            self.assertEqual(DB(cfg.db_path).recover(), 1)  # "reinicio": nueva conexión
            self.assertEqual(db.pending_count(), 1)

    def test_el_ciclo_sobrevive_a_un_reinicio(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp)
            db = DB(cfg.db_path)
            db.kv_set("cycle", 7)
            self.assertEqual(DB(cfg.db_path).kv_get("cycle"), "7")


class TestScoring(unittest.TestCase):
    def test_filtros_duros_y_puntuacion(self):
        cfg = Config()
        bueno = {"full_name": "x/cli", "stars": 5000, "pushed_at": "2999-01-01T00:00:00+00:00",
                 "license": "MIT", "size_kb": 100, "description": "python cli"}
        sin_licencia = {**bueno, "license": None}
        self.assertTrue(passes_hard_filters(bueno, cfg))
        self.assertFalse(passes_hard_filters(sin_licencia, cfg))
        self.assertGreater(score_repo(bueno, "python cli", cfg), score_repo(sin_licencia, "python cli", cfg))


class TestSandbox(unittest.TestCase):
    def test_timeout_mata_el_proceso(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp, sandbox_timeout_s=2)
            res = sandbox_run([sys.executable, "-c", "import time; time.sleep(30)"], Path(tmp), cfg)
            self.assertTrue(res.timed_out)
            self.assertLess(res.duration, 10)

    def test_no_filtra_variables_de_entorno(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(os.environ, {"SECRETO_TEST": "abc"}):
            cfg = make_cfg(tmp)
            res = sandbox_run([sys.executable, "-c", "import os; print(os.environ.get('SECRETO_TEST'))"],
                              Path(tmp), cfg)
            self.assertEqual(res.stdout.strip(), "None")


class TestAnalyzer(unittest.TestCase):
    def test_detecta_malas_practicas(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "m.py").write_text("def f(x=[]):\n    try:\n        eval('1')\n    except:\n        pass\n")
            malas = analyze_repo(Path(tmp))["malas_practicas"]
            self.assertEqual(len(malas), 3)


class TestReintentos(unittest.TestCase):
    def test_reintenta_tras_fallo_de_red(self):
        cfg = Config(simulate=False, http_retries=3)
        gh = GitHubClient(cfg, LOG)
        ok = mock.MagicMock()
        ok.__enter__.return_value.read.return_value = b'{"items": []}'
        ok.__enter__.return_value.headers = {"X-RateLimit-Remaining": "50"}
        with mock.patch("urllib.request.urlopen", side_effect=[URLError("caido"), ok]) as m, \
             mock.patch("time.sleep") as sleep, mock.patch("json.load", return_value={"items": []}):
            self.assertEqual(gh.search("python"), [])
            self.assertEqual(m.call_count, 2)
            sleep.assert_called()

    def test_se_rinde_tras_agotar_reintentos(self):
        cfg = Config(simulate=False, http_retries=2)
        gh = GitHubClient(cfg, LOG)
        with mock.patch("urllib.request.urlopen", side_effect=URLError("caido")), mock.patch("time.sleep"):
            self.assertEqual(gh.search("python"), [])


class TestCicloCompleto(unittest.TestCase):
    def test_simulacion_estudia_repos_y_limpia_disco(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp)
            db, gh = DB(cfg.db_path), GitHubClient(cfg, LOG)
            for c in range(1, 6):
                agent.run_cycle(cfg, db, gh, LOG, c)
            self.assertGreaterEqual(db.done_count(), 3)
            self.assertEqual(list(cfg.repos_dir.iterdir()), [])
            self.assertEqual(list(cfg.sandbox_dir.iterdir()), [])
            self.assertTrue(any(cfg.knowledge_dir.glob("*.md")))
            self.assertTrue((cfg.base_dir / "STATUS.md").exists())


if __name__ == "__main__":
    unittest.main()
