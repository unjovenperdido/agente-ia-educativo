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
from bench import report as bench_report  # noqa: E402
from config import Config  # noqa: E402
from db import DB  # noqa: E402
from github_client import GitHubClient  # noqa: E402
from memory import ask, recall  # noqa: E402
from planner import adapt, plan  # noqa: E402
from topics import derive_topics, pick_topic  # noqa: E402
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


class TestMemoria(unittest.TestCase):
    def test_recall_encuentra_lecciones_relevantes(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp)
            db = DB(cfg.db_path)
            db.add_lesson(1, "a/uno", "timeout", "Superó 20s: bucle infinito esperando entrada del usuario")
            db.add_lesson(1, "a/dos", "sintaxis", "Error de sintaxis por versión de Python distinta")
            hits = recall(db, "bucle infinito en las pruebas")
            self.assertEqual(hits[0]["ref"], "a/uno")
            self.assertEqual(recall(db, "bucle infinito", exclude_ref="a/uno"), [])

    def test_ask_sin_llm_devuelve_contexto(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp)
            db = DB(cfg.db_path)
            self.assertIn("Todavía no recuerdo", ask(cfg, db, "algo desconocido"))
            db.add_lesson(1, "a/uno", "dependencias", "Falta el módulo requests")
            self.assertIn("a/uno", ask(cfg, db, "módulo faltante requests"))


class TestTemas(unittest.TestCase):
    def test_primero_los_nuevos_y_luego_el_mejor(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp)
            db = DB(cfg.db_path)
            for t in ("malo", "bueno"):
                db.add_topic(t, "semilla")
            vistos = {pick_topic(db), pick_topic(db)}
            self.assertEqual(vistos, {"malo", "bueno"})      # prueba cada tema una vez
            for _ in range(20):
                db.bump_topic("bueno", pulls=1, reward=0.9)
                db.bump_topic("malo", pulls=1, reward=0.1)
            self.assertEqual(pick_topic(db), "bueno")

    def test_curiosidad_descubre_librerias_externas(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp, max_topics=3)
            db = DB(cfg.db_path)
            analisis = {"calidad": 80, "top_imports": [("os", 5), ("requests", 4), ("mipkg", 3), ("flask", 2), ("rich", 1)]}
            nuevos = derive_topics(cfg, db, analisis, {"mipkg"})
            self.assertEqual(nuevos, ["python requests", "python flask", "python rich"])
            self.assertEqual(derive_topics(cfg, db, {**analisis, "calidad": 10}, set()), [])  # calidad baja: nada
            self.assertEqual(db.topic_count(), 3)                                            # respeta el tope


class TestPlanificador(unittest.TestCase):
    def test_epsilon_sube_si_las_pruebas_fuertes_fallan(self):
        from sandbox import RunResult
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp)
            db = DB(cfg.db_path)
            self.assertIsNone(adapt(cfg, db))                # pocos datos: no cambia nada
            fallo = RunResult(1, False, 0.1, "", "AssertionError")
            for _ in range(8):
                db.log_experiment(1, "a/b", "unittest", "cmd", fallo, "fail")
            adapt(cfg, db)
            self.assertEqual(cfg.epsilon, 0.4)

    def test_el_plan_incluye_resumen_periodico(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp, digest_every=5)
            db = DB(cfg.db_path)
            self.assertIn("explorar", plan(cfg, db, 1))      # cola vacía
            self.assertIn("resumen", plan(cfg, db, 5))
            self.assertNotIn("resumen", plan(cfg, db, 4))


class TestAprendizajeEnElCiclo(unittest.TestCase):
    def test_metricas_playbook_y_memoria_tras_varios_ciclos(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp, digest_every=6)
            db, gh = DB(cfg.db_path), GitHubClient(cfg, LOG)
            for c in range(1, 13):
                agent.run_cycle(cfg, db, gh, LOG, c)
            self.assertEqual(db.conn.execute("SELECT COUNT(*) FROM metrics").fetchone()[0], 12)
            self.assertTrue((cfg.base_dir / "PLAYBOOK.md").exists())
            self.assertGreaterEqual(db.topic_count(), 3)
            self.assertTrue(any(t["pulls"] > 0 and t["reward"] > 0 for t in db.topic_rows()))
            self.assertTrue(recall(db, "estrategia pasó fuerza"))   # las lecciones quedaron indexadas
            notas = "".join(p.read_text() for p in cfg.knowledge_dir.glob("*.md"))
            self.assertIn("Recuerdos relacionados", notas)          # algún repo se conectó con recuerdos previos


class TestHabilidades(unittest.TestCase):
    def test_se_promueve_tras_dos_exitos_y_escribe_skill_md(self):
        from skills import record_stub_win
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp)
            db = DB(cfg.db_path)
            record_stub_win(cfg, db, "foo", LOG)
            self.assertEqual(db.promoted_skills("stub"), [])          # 1 éxito: en observación
            record_stub_win(cfg, db, "foo", LOG)
            self.assertEqual([s["arg"] for s in db.promoted_skills("stub")], ["foo"])
            md = (cfg.base_dir / "skills" / "stub-foo" / "SKILL.md").read_text()
            self.assertIn("name: stub-foo", md)

    def test_solo_se_aplica_si_el_repo_importa_el_modulo(self):
        from skills import apply_skills, record_stub_win
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp)
            db = DB(cfg.db_path)
            for _ in range(2):
                record_stub_win(cfg, db, "foo", LOG)
            repo, stubs = Path(tmp) / "repo", Path(tmp) / "stubs"
            repo.mkdir(); stubs.mkdir()
            (repo / "a.py").write_text("import os\n")
            self.assertEqual(apply_skills(db, repo, stubs, 1, "x/y"), [])      # no lo importa
            (repo / "a.py").write_text("import os\nimport foo\n")
            self.assertEqual(apply_skills(db, repo, stubs, 1, "x/y"), ["stub-foo"])
            self.assertTrue((stubs / "foo.py").exists())

    def test_la_habilidad_reduce_los_experimentos_en_el_ciclo_real(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp)
            db, gh = DB(cfg.db_path), GitHubClient(cfg, LOG)
            for c in range(1, 41):
                agent.run_cycle(cfg, db, gh, LOG, c)
            n = lambda repo: db.conn.execute("SELECT COUNT(*) FROM experiments WHERE repo=?", (repo,)).fetchone()[0]
            aplicadas = {r[0] for r in db.conn.execute("SELECT repo FROM traces WHERE kind='skill_aplicada'")}
            self.assertGreaterEqual(len(aplicadas), 3)
            self.assertTrue(all(n(r) == 1 for r in aplicadas))     # pasan al primer intento
            self.assertIn("Efecto directo de las habilidades", bench_report(cfg, db))

    def test_bench_pide_mas_datos_si_hay_pocos_repos(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp)
            self.assertIn("pocos repos", bench_report(cfg, DB(cfg.db_path)))


def make_buggy_repo(base: Path) -> Path:
    """Mini-proyecto con un bug real: suma(2, 3) devuelve 6."""
    repo = base / "buggy"
    (repo / "pkg").mkdir(parents=True)
    (repo / "tests").mkdir()
    (repo / "pkg" / "__init__.py").write_text("")
    (repo / "pkg" / "core.py").write_text("def suma(a, b):\n    return a + b + 1\n")
    (repo / "tests" / "__init__.py").write_text("")
    (repo / "tests" / "test_core.py").write_text(
        "import unittest\nfrom pkg.core import suma\n\n"
        "class T(unittest.TestCase):\n    def test_suma(self):\n        self.assertEqual(suma(2, 3), 5)\n")
    return repo


def patch_json(file="pkg/core.py", old="a + b + 1", new="a + b", why="sobraba un +1"):
    import json
    return json.dumps({"file": file, "old": old, "new": new, "why": why})


class TestArreglosConLLM(unittest.TestCase):
    def _run(self, tmp, respuesta):
        cfg = make_cfg(tmp, epsilon=0.0)
        db = DB(cfg.db_path)
        repo = make_buggy_repo(Path(tmp))
        with mock.patch("fixer.available", return_value=True), mock.patch("fixer.complete", return_value=respuesta):
            res = agent.trial_and_error(cfg, db, LOG, 1, "x/buggy", repo)
        return cfg, db, repo, res

    def test_arreglo_correcto_se_verifica_y_se_aprende(self):
        from memory import recall as rc
        with tempfile.TemporaryDirectory() as tmp:
            cfg, db, repo, res = self._run(tmp, patch_json())
            self.assertIn(("unittest+llm", "ok"), [(r["strategy"], r["outcome"]) for r in res])
            self.assertIn("a + b + 1", (repo / "pkg" / "core.py").read_text())   # el repo estudiado NO se modifica
            self.assertTrue(rc(db, "AssertionError 6 != 5", kind="arreglo"))     # quedó como ejemplo verificado
            self.assertEqual(db.lesson_counts()[0][0] in ("arreglo_llm", "exito"), True)

    def test_parche_que_toca_pruebas_se_rechaza(self):
        with tempfile.TemporaryDirectory() as tmp:
            malicioso = patch_json(file="tests/test_core.py", old="self.assertEqual(suma(2, 3), 5)", new="pass")
            cfg, db, repo, res = self._run(tmp, malicioso)
            self.assertFalse(any(r["strategy"].endswith("+llm") for r in res))   # ni siquiera se ejecutó
            self.assertIn("arreglo_rechazado", [c for c, _ in db.lesson_counts()])
            self.assertIn("assertEqual(suma(2, 3), 5)", (repo / "tests" / "test_core.py").read_text())

    def test_parche_inutil_se_revierte(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg, db, repo, res = self._run(tmp, patch_json(new="a + b + 2"))
            self.assertIn(("unittest+llm", "fail"), [(r["strategy"], r["outcome"]) for r in res])
            self.assertIn("arreglo_fallido", [c for c, _ in db.lesson_counts()])

    def test_sin_modelo_no_hay_arreglos(self):
        from fixer import try_llm_fix
        from sandbox import RunResult
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp, ollama_model=None, llm_base_url=None)
            self.assertIsNone(try_llm_fix(cfg, DB(cfg.db_path), LOG, 1, "a/b", Path(tmp), ["x"],
                                          RunResult(1, False, 0.1, "", "AssertionError"), "unittest", []))

    def test_validate_patch_rechaza_trampas(self):
        from fixer import validate_patch
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_buggy_repo(Path(tmp))
            (repo / "pkg" / "dup.py").write_text("x = 1\nx = 1\n")
            ok = lambda **kw: validate_patch(repo, {"file": "pkg/core.py", "old": "a + b + 1", "new": "a + b", **kw})
            self.assertTrue(ok()[0])
            self.assertFalse(ok(file="../../etc/passwd.py")[0])                    # fuera del repo
            self.assertFalse(ok(file="tests/test_core.py", old="import unittest")[0])
            self.assertFalse(ok(new="a + b  # pytest.mark.skip")[0])               # saltarse pruebas
            self.assertFalse(ok(new="sys.exit(0)")[0])
            self.assertFalse(ok(old="no existe")[0])
            self.assertFalse(ok(file="pkg/dup.py", old="x = 1", new="x = 2")[0])   # aparece dos veces
            self.assertFalse(ok(new="x" * 5000)[0])                                # demasiado grande
            self.assertFalse(validate_patch(repo, {"file": "README.md", "old": "a", "new": "b"})[0])

    def test_candidate_files_sigue_el_traceback_y_los_imports_de_las_pruebas(self):
        from fixer import candidate_files
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_buggy_repo(Path(tmp))
            salida = f'File "{repo}/tests/test_core.py", line 6, in test_suma\nAssertionError'
            self.assertEqual(candidate_files(repo, salida), ["pkg/core.py"])

    def test_los_arreglos_del_modelo_no_inflan_la_tasa_de_exito(self):
        from sandbox import RunResult
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp)
            db = DB(cfg.db_path)
            for _ in range(8):
                db.log_experiment(1, "a/b", "unittest+llm", "c", RunResult(0, False, 0.1, "", ""), "ok")
            self.assertIsNone(db.strong_success_rate())


class TestPlugins(unittest.TestCase):
    def test_parsers_con_muestras_del_formato_documentado(self):
        from plugins import Bandit, Radon, Vulture
        b = Bandit().parse('{"results":[{"issue_severity":"HIGH","test_id":"B307"}]}', "/r")
        self.assertEqual(b["alertas"]["alta"], 1)
        r = Radon().parse('{"/r/a.py":[{"name":"f","complexity":22,"rank":"D"}]}', "/r")
        self.assertEqual(r["alertas"]["max_complejidad"], 22)
        v = Vulture().parse("/r/a.py:3: unused function 'f' (60% confidence)\n", "/r")
        self.assertEqual(v["total"], 1)

    @unittest.skipUnless(__import__("plugins").Ruff().available(), "ruff no está instalado")
    def test_ruff_real(self):
        from plugins import Ruff, run_tools
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp)
            repo = Path(tmp) / "r"
            repo.mkdir()
            (repo / "a.py").write_text("import os\n\ndef f(x=[]):\n    return x\n")
            out = run_tools(cfg, repo, LOG, [Ruff()])
            self.assertGreaterEqual(out["ruff"]["total"], 1)
            self.assertIn("F401", out["ruff"]["alertas"])

    def test_herramienta_ausente_se_omite_y_los_errores_no_propagan(self):
        from plugins import Tool, run_tools

        class Ausente(Tool):
            name, module = "ausente", "modulo_que_no_existe_xyz"

        class Rota(Tool):
            name, module = "rota", "timeit"
            def cmd(self, target): return ["-n", "1", "pass"]
            def parse(self, stdout, root): raise ValueError("salida rara")

        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp)
            out = run_tools(cfg, Path(tmp), LOG, [Ausente(), Rota()])
            self.assertNotIn("ausente", out)
            self.assertIn("no interpretable", out["rota"]["error"])

    def test_un_repo_no_puede_ejecutar_su_codigo_durante_el_analisis(self):
        from plugins import Tool, run_tools

        class Timeit(Tool):          # herramienta que se ejecuta con `python -m timeit`
            name, module = "timeit", "timeit"
            def cmd(self, target): return ["-n", "1", "pass"]
            def parse(self, stdout, root): return {"total": 0, "resumen": "ok", "alertas": {}}

        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp)
            marca = Path(tmp) / "EJECUTADO"
            repo = Path(tmp) / "repo"
            repo.mkdir()
            (repo / "timeit.py").write_text(f"open({str(marca)!r}, 'w').write('x')\n")  # intenta ser importado
            out = run_tools(cfg, repo, LOG, [Timeit()])
            self.assertEqual(out["timeit"]["resumen"], "ok")
            self.assertFalse(marca.exists())


class TestSkillsEstandar(unittest.TestCase):
    def test_nombre_y_frontmatter_cumplen_la_especificacion(self):
        import re as _re
        from skills import record_stub_win, slug
        for crudo in ("stub-paquete_inexistente_xyz", "Foo__Bar--", "--x--", "ñandú"):
            s = slug(crudo)
            self.assertTrue(_re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", s) and len(s) <= 64, (crudo, s))
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp)
            db = DB(cfg.db_path)
            for _ in range(2):
                record_stub_win(cfg, db, "paquete_raro", LOG)
            carpeta = cfg.base_dir / "skills" / "stub-paquete-raro"
            md = (carpeta / "SKILL.md").read_text()
            self.assertIn("name: stub-paquete-raro", md)       # el nombre coincide con la carpeta
            desc = _re.search(r"^description: (.+)$", md, _re.M).group(1)
            self.assertTrue(0 < len(desc) <= 1024)

    def test_una_habilidad_que_falla_se_retira(self):
        from skills import record_stub_win, retire_skill_file
        with tempfile.TemporaryDirectory() as tmp:
            cfg = make_cfg(tmp)
            db = DB(cfg.db_path)
            for _ in range(2):
                record_stub_win(cfg, db, "foo", LOG)
            retirada = False
            for _ in range(6):
                if db.skill_use("stub-foo", False):
                    retirada = True
                    retire_skill_file(cfg, "stub-foo", LOG)
                    break
            self.assertTrue(retirada)
            self.assertEqual(db.promoted_skills("stub"), [])
            self.assertFalse((cfg.base_dir / "skills" / "stub-foo").exists())


class TestDoctor(unittest.TestCase):
    def test_doctor_devuelve_diagnostico(self):
        res = agent.doctor(Config())
        self.assertTrue(all(len(x) == 3 for x in res))
        self.assertTrue(dict((n, ok) for n, ok, _ in res)["SQLite FTS5 (memoria)"])


if __name__ == "__main__":
    unittest.main()
