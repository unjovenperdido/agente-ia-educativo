"""Comprobaciones de seguridad del proyecto Android (sin compilarlo): permisos mínimos, solo HTTPS, sin copias de seguridad."""
import re
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent / "android"
MANIFEST = (RAIZ / "app/src/main/AndroidManifest.xml").read_text()


class TestAndroidSeguridad(unittest.TestCase):
    def test_solo_permiso_internet(self):
        self.assertEqual(re.findall(r'uses-permission android:name="([^"]+)"', MANIFEST),
                         ["android.permission.INTERNET"])

    def test_sin_http_en_claro_ni_backups(self):
        self.assertIn('android:usesCleartextTraffic="false"', MANIFEST)
        self.assertIn('android:allowBackup="false"', MANIFEST)
        self.assertNotIn("debuggable", MANIFEST)
        cfg = (RAIZ / "app/src/main/res/xml/network_security_config.xml").read_text()
        self.assertIn('cleartextTrafficPermitted="false"', cfg)
        self.assertNotIn('src="user"', cfg)

    def test_una_sola_actividad_exportada(self):
        self.assertEqual(MANIFEST.count('android:exported="true"'), 1)
        self.assertEqual(len(re.findall(r"<(service|receiver|provider)\b", MANIFEST)), 0)

    def test_sin_dependencias_externas_ni_secretos(self):
        g = (RAIZ / "app/build.gradle").read_text()
        self.assertNotIn("implementation ", g)
        self.assertIn("debuggable false", g)
        for f in RAIZ.rglob("*"):
            if f.is_file() and f.suffix in {".java", ".gradle", ".xml", ".properties"}:
                t = f.read_text()
                self.assertNotRegex(t, r"(sk-[A-Za-z0-9]{20,}|xai-[A-Za-z0-9]{20,}|gsk_[A-Za-z0-9]{20,})", str(f))

    def test_llm_exige_https_y_no_sigue_redirecciones(self):
        j = (RAIZ / "app/src/main/java/ia/agente/app/Llm.java").read_text()
        self.assertIn('"https".equals(u.getProtocol())', j)
        self.assertIn("setInstanceFollowRedirects(false)", j)

    def test_herramientas_bloquean_redes_internas(self):
        j = (RAIZ / "app/src/main/java/ia/agente/app/Tools.java").read_text()
        for m in ("isLoopbackAddress", "isSiteLocalAddress", "isLinkLocalAddress"):
            self.assertIn(m, j)


class TestLogicaPura(unittest.TestCase):
    @unittest.skipUnless(__import__("shutil").which("javac"), "sin javac")
    def test_comprobaciones_java(self):
        import subprocess
        import tempfile
        d = RAIZ / "app/src/main/java/ia/agente/app"
        with tempfile.TemporaryDirectory() as out:
            c = subprocess.run(["javac", "-d", out, *(str(d / f"{n}.java") for n in ("Guarda", "Escaner", "Complejidad", "Hechos")),
                                str(RAIZ / "tests/RazonamientoCheck.java")], capture_output=True, text=True)
            self.assertEqual(c.returncode, 0, c.stderr)
            r = subprocess.run(["java", "-cp", out, "ia.agente.app.RazonamientoCheck"], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_memoria_es_local_y_no_entra_en_backups(self):
        j = (RAIZ / "app/src/main/java/ia/agente/app/Memoria.java").read_text()
        self.assertIn("MODE_PRIVATE", j)
        self.assertIn('<exclude domain="sharedpref" />', (RAIZ / "app/src/main/res/xml/data_extraction_rules.xml").read_text())


if __name__ == "__main__":
    unittest.main()
