"""Aplicación de escritorio local: un panel web que SOLO escucha en 127.0.0.1.

Seguridad (lo que sí hace):
  - Escucha solo en loopback; cada arranque genera un token aleatorio que va en la URL y en una cabecera
    personalizada (X-Token): otras webs abiertas en tu navegador no pueden llamar a la API (CSRF/CORS).
  - Comprueba la cabecera Host (anti "DNS rebinding"), limita el tamaño de las peticiones y no sirve archivos del disco.
  - La clave de API se guarda en un archivo con permisos 0600, nunca se devuelve a la interfaz ni se escribe en el log.
  - Todo lo que el modelo escribe/ejecuta va a la sandbox. Si no hay `bubblewrap` funcionando (sin red, solo su
    carpeta) la ejecución de código está DESACTIVADA salvo que lo permitas de forma explícita en Ajustes.
Lo que NO hace: no es un aislamiento total frente a código malicioso; no cifra tus datos en disco.
"""
from __future__ import annotations

import base64
import binascii
import hmac
import json
import logging
import os
import secrets
import shutil
import subprocess
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import conversaciones
import documentos
from config import Config
from db import DB

MAX_BODY = 20_000
MAX_SUBIDA = {"/api/doc": 8_000_000, "/api/subir": 28_000_000}      # JSON con el archivo en base64
def _num(x) -> bool:
    """Entero decimal ASCII (str.isdigit() acepta dígitos como «²», que luego rompen int())."""
    t = str(x)
    return t.isascii() and t.isdigit() and len(t) < 12


def url_modelo_valida(url: str) -> bool:
    """https en cualquier host, o http solo hacia esta misma máquina. Se compara el host ya analizado:
    comprobar el prefijo de texto dejaría pasar «http://127.0.0.1.evil.com» y la clave viajaría sin cifrar."""
    from urllib.parse import urlparse
    try:
        u = urlparse(url)
        host = u.hostname or ""
    except ValueError:
        return False
    if u.scheme == "https":
        return bool(host)
    return u.scheme == "http" and host in ("127.0.0.1", "localhost", "::1")


CAMPOS = ("llm_base_url", "llm_model", "llm_model_capaz", "ollama_model", "stt_model", "whisper_model")
SECRETOS = ("llm_api_key", "github_token")
MEDIA = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".mp3", ".wav", ".m4a", ".ogg", ".flac", ".mp4", ".mkv", ".webm", ".mov"}
MAX_MEDIA = 20_000_000


def data_dir() -> Path:
    return Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share")) / "agente-ia"


def config_path() -> Path:
    return Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "agente-ia" / "ajustes.json"


def cargar_ajustes() -> dict:
    try:
        return json.loads(config_path().read_text())
    except (OSError, ValueError):
        return {}


def guardar_ajustes(a: dict) -> None:
    p = config_path()
    p.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    tmp = p.with_suffix(".tmp")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)   # permisos antes de escribir la clave
    with os.fdopen(fd, "w") as f:
        json.dump(a, f)
    os.replace(tmp, p)


def bwrap_funciona() -> bool:
    if not shutil.which("bwrap"):
        return False
    try:
        r = subprocess.run(["bwrap", "--ro-bind", "/usr", "/usr", "--ro-bind-try", "/lib", "/lib",
                            "--ro-bind-try", "/lib64", "/lib64", "--ro-bind-try", "/bin", "/bin",
                            "--unshare-net", "--unshare-pid", "--dev", "/dev", "true"],
                           capture_output=True, timeout=10)
        return r.returncode == 0
    except Exception:
        return False


def construir_config(ajustes: dict, aislado: bool) -> Config:
    cfg = Config(simulate=False)
    cfg.base_dir = data_dir()
    for k in CAMPOS:
        if ajustes.get(k):
            setattr(cfg, k, ajustes[k])
    if ajustes.get("llm_api_key"):
        cfg.llm_api_key = ajustes["llm_api_key"]
    if ajustes.get("github_token"):
        cfg.github_token = ajustes["github_token"]
    cfg.use_bwrap = aislado
    cfg.sin_ejecucion = not (aislado or ajustes.get("permitir_sin_aislamiento"))
    cfg.ensure_dirs()
    return cfg


class Estado:
    def __init__(self):
        self.token = secrets.token_urlsafe(24)
        self.ajustes = cargar_ajustes()
        self.aislado = bwrap_funciona()
        self.lock = threading.Lock()
        self.job: dict = {"estado": "libre"}
        self.pasos: list[str] = []

    def cfg(self) -> Config:
        return construir_config(self.ajustes, self.aislado)

    def lanzar(self, nombre: str, fn) -> bool:
        with self.lock:
            if self.job.get("estado") == "ejecutando":
                return False
            self.job = {"estado": "ejecutando", "nombre": nombre, "inicio": time.time()}

        def correr():
            try:
                res = fn()
                self.job = {"estado": "listo", "nombre": nombre, "resultado": res, "fin": time.time()}
            except Exception as e:      # el panel nunca debe caerse por un fallo del modelo o de una herramienta
                self.job = {"estado": "error", "nombre": nombre, "resultado": f"{type(e).__name__}: {e}", "fin": time.time()}
        threading.Thread(target=correr, daemon=True).start()
        return True


def resumen(st: Estado) -> dict:
    cfg = st.cfg()
    import escuela
    from curriculo import EJERCICIOS
    p = escuela.progreso(DB(cfg.db_path))
    a = st.ajustes
    d = DB(cfg.db_path)
    ap = {"ciclo": int(d.kv_get("cycle", 0)),
          "repos": {r["status"]: r["n"] for r in d.conn.execute("SELECT status, COUNT(*) n FROM repos GROUP BY status")},
          "lecciones": d.conn.execute("SELECT COUNT(*) FROM lessons").fetchone()[0],
          "recientes": [f"{r['repo']}: {r['text']}" for r in d.conn.execute("SELECT repo, text FROM lessons ORDER BY id DESC LIMIT 8")]}
    return {"job": st.job, "pasos": st.pasos, "aprendizaje": ap, "aislado": st.aislado, "sin_ejecucion": cfg.sin_ejecucion,
            "modelo": bool(cfg.llm_base_url or cfg.ollama_model),
            "ajustes": {"llm_base_url": a.get("llm_base_url", ""), "llm_model": a.get("llm_model", ""), "llm_model_capaz": a.get("llm_model_capaz", ""),
                        "ollama_model": a.get("ollama_model", ""), "tiene_clave": bool(a.get("llm_api_key")),
                        "stt_model": a.get("stt_model", ""), "whisper_model": a.get("whisper_model", ""),
                        "tiene_github": bool(a.get("github_token")),
                        "permitir_sin_aislamiento": bool(a.get("permitir_sin_aislamiento"))},
            "escuela": {"nivel": escuela.nivel_desbloqueado(p),
                        "resueltos": sum(1 for v in p.values() if v.get("resuelto")), "total": len(EJERCICIOS)},
            "datos": str(cfg.base_dir)}


def hacer_chat(st: Estado, conv: int, texto: str):
    import asistente
    cfg = st.cfg()
    db = DB(cfg.db_path)
    previo = conversaciones.historial(db, conv)
    conversaciones.agregar(db, conv, "user", texto)
    st.pasos = []
    r = asistente.resolver(cfg, db, texto, historial=previo, on_paso=st.pasos.append)
    conversaciones.agregar(db, conv, "assistant", r["respuesta"], r.get("detalle", []))
    return {"conv": conv, "respuesta": r["respuesta"]}


def hacer_ciclos(st: Estado, n: int):
    """Ciclos del agente que estudia repositorios de GitHub (el bucle original). Ejecuta código ajeno: solo con aislamiento."""
    import agent
    from github_client import GitHubClient
    cfg = st.cfg()
    if not st.aislado:
        return {"error": "Estudiar repositorios ejecuta código ajeno: instala bubblewrap (sudo apt install bubblewrap)."}
    cfg.simulate, cfg.execute_untrusted, cfg.install_deps = False, True, False
    log = logging.getLogger("agente")
    db, gh = DB(cfg.db_path), GitHubClient(cfg, log)
    db.recover()
    hechos = 0
    for _ in range(max(1, min(n, 10))):
        ciclo = int(db.kv_get("cycle", 0)) + 1
        agent.run_cycle(cfg, db, gh, log, ciclo)
        db.kv_set("cycle", ciclo)
        hechos += 1
    return {"ciclos": hechos}


def hacer_tarea(st: Estado, texto: str):
    import asistente
    cfg = st.cfg()
    r = asistente.resolver(cfg, DB(cfg.db_path), texto)
    asistente.guardar(cfg, texto, r)
    return r["respuesta"]


def hacer_escuela(st: Estado, n: int):
    import escuela
    cfg = st.cfg()
    if cfg.sin_ejecucion:
        return {"error": "Sin aislamiento: instala bubblewrap (sudo apt install bubblewrap) o permítelo en Ajustes."}
    return escuela.sesion(cfg, DB(cfg.db_path), max(1, min(n, 15)))


def manejador(st: Estado, puerto: int):
    hosts = {f"127.0.0.1:{puerto}", f"localhost:{puerto}"}

    class H(BaseHTTPRequestHandler):
        server_version = "AgenteIA"

        def log_message(self, *a):          # sin registrar URLs (llevan el token)
            pass

        def _send(self, code: int, body: bytes, ctype: str):
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header("Content-Security-Policy",
                             "default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; connect-src 'self'")
            self.end_headers()
            self.wfile.write(body)

        def _json(self, code: int, obj):
            self._send(code, json.dumps(obj, ensure_ascii=False).encode(), "application/json; charset=utf-8")

        def _host_ok(self) -> bool:
            return self.headers.get("Host", "") in hosts

        def _token_ok(self, t: str | None) -> bool:
            return bool(t) and hmac.compare_digest(t, st.token)

        def do_GET(self):
            try:
                self._get()
            except Exception:
                logging.getLogger("app").exception("error en GET %s", self.path.split("?")[0])
                self._json(500, {"error": "error interno"})

        def do_POST(self):
            try:
                self._post()
            except Exception:
                logging.getLogger("app").exception("error en POST %s", self.path)
                self._json(500, {"error": "error interno"})

        def _get(self):
            if not self._host_ok():
                return self._json(403, {"error": "host no permitido"})
            ruta, _, q = self.path.partition("?")
            if ruta == "/":
                t = dict(x.split("=", 1) for x in q.split("&") if "=" in x).get("t")
                if not self._token_ok(t):
                    return self._send(403, "Abre la dirección completa que mostró el programa.".encode(), "text/plain; charset=utf-8")
                return self._send(200, PAGINA.encode(), "text/html; charset=utf-8")
            if not self._token_ok(self.headers.get("X-Token")):
                return self._json(404, {"error": "no encontrado"})
            db = DB(st.cfg().db_path)
            par = dict(x.split("=", 1) for x in q.split("&") if "=" in x)
            if ruta == "/api/estado":
                return self._json(200, resumen(st))
            if ruta == "/api/conversaciones":
                return self._json(200, conversaciones.listar(db))
            if ruta == "/api/conversacion" and _num(par.get("id", "")):
                return self._json(200, conversaciones.mensajes(db, int(par["id"])))
            if ruta == "/api/exportar" and _num(par.get("id", "")):
                return self._send(200, conversaciones.exportar_md(db, int(par["id"])).encode(), "text/markdown; charset=utf-8")
            if ruta == "/api/docs":
                return self._json(200, documentos.listar(db))
            if ruta == "/api/memoria":
                return self._json(200, json.loads(db.kv_get("hechos", "[]") or "[]"))
            self._json(404, {"error": "no encontrado"})

        def _post(self):
            if not self._host_ok() or not self._token_ok(self.headers.get("X-Token")):
                return self._json(403, {"error": "no autorizado"})
            try:
                n = int(self.headers.get("Content-Length", "0"))
                if n < 0 or n > MAX_SUBIDA.get(self.path, MAX_BODY):
                    return self._json(413, {"error": "petición demasiado grande"})
                datos = json.loads(self.rfile.read(n) or b"{}")
                if not isinstance(datos, dict):
                    raise ValueError
            except ValueError:
                return self._json(400, {"error": "JSON inválido"})
            db = DB(st.cfg().db_path)
            if self.path == "/api/chat":
                texto = str(datos.get("texto", "")).strip()[:4000]
                if not texto:
                    return self._json(400, {"error": "escribe un mensaje"})
                conv = datos.get("conv")
                conv = int(conv) if _num(conv) and conversaciones.existe(db, int(conv)) else conversaciones.crear(db)
                ok = st.lanzar("chat", lambda: hacer_chat(st, conv, texto))
                return self._json(200, {"ok": ok, "conv": conv})
            if self.path == "/api/conversacion/borrar" and _num(datos.get("id", "")):
                conversaciones.borrar(db, int(datos["id"]))
                return self._json(200, {"ok": True})
            if self.path in ("/api/doc", "/api/subir"):
                try:
                    nombre = str(datos.get("nombre", ""))[:200]
                    raw = base64.b64decode(str(datos.get("b64", "")), validate=True)
                    if self.path == "/api/doc":
                        return self._json(200, documentos.agregar(db, nombre, raw))
                    ext = Path(nombre).suffix.lower()
                    if ext not in MEDIA or len(raw) > MAX_MEDIA:
                        raise ValueError("formato no admitido o archivo mayor de 20 MB")
                    import asistente
                    destino = asistente.workspace(st.cfg()) / "subidos"
                    destino.mkdir(exist_ok=True)
                    seguro = documentos.nombre_seguro(nombre)
                    (destino / seguro).write_bytes(raw)
                    return self._json(200, {"ruta": f"subidos/{seguro}"})
                except (ValueError, binascii.Error) as e:
                    return self._json(400, {"error": str(e) or "archivo inválido"})
            if self.path == "/api/doc/borrar" and _num(datos.get("id", "")):
                documentos.borrar(db, int(datos["id"]))
                return self._json(200, {"ok": True})
            if self.path == "/api/memoria/borrar":
                hs = json.loads(db.kv_get("hechos", "[]") or "[]")
                quitar = hs if datos.get("todo") else ([hs[int(datos["i"])]] if _num(datos.get("i", "")) and int(datos["i"]) < len(hs) else [])
                for h in quitar:
                    if db.has_fts:
                        with db.conn:
                            db.conn.execute("DELETE FROM memory_fts WHERE kind='hecho' AND text=?", (h,))
                db.kv_set("hechos", json.dumps([h for h in hs if h not in quitar], ensure_ascii=False))
                return self._json(200, {"ok": True})
            if self.path == "/api/ciclos":
                n_c = min(50, int(datos.get("n", 1))) if _num(datos.get("n", 1)) else 1
                return self._json(200, {"ok": st.lanzar("aprendizaje", lambda: hacer_ciclos(st, n_c))})
            if self.path == "/api/tarea":
                texto = str(datos.get("texto", "")).strip()[:2000]
                if not texto:
                    return self._json(400, {"error": "escribe una tarea"})
                return self._json(200, {"ok": st.lanzar("tarea", lambda: hacer_tarea(st, texto))})
            if self.path == "/api/escuela":
                n_ej = min(10, int(datos.get("n", 3))) if _num(datos.get("n", 3)) else 3
                return self._json(200, {"ok": st.lanzar("escuela", lambda: hacer_escuela(st, n_ej))})
            if self.path == "/api/ajustes":
                a = dict(st.ajustes)
                for k in CAMPOS:
                    if k in datos:
                        a[k] = str(datos[k]).strip()[:200]
                for k in SECRETOS:
                    if datos.get(k):
                        a[k] = str(datos[k]).strip()[:300]
                if datos.get("borrar_clave"):
                    a.pop("llm_api_key", None)
                if datos.get("borrar_github"):
                    a.pop("github_token", None)
                if "permitir_sin_aislamiento" in datos:
                    a["permitir_sin_aislamiento"] = bool(datos["permitir_sin_aislamiento"])
                url = a.get("llm_base_url", "")
                if url and not url_modelo_valida(url):
                    return self._json(400, {"error": "la URL del modelo debe ser https:// (o local)"})
                guardar_ajustes(a)
                st.ajustes = a
                return self._json(200, {"ok": True})
            self._json(404, {"error": "no encontrado"})
    return H


def crear_servidor(puerto: int = 0):
    st = Estado()
    srv = ThreadingHTTPServer(("127.0.0.1", puerto), lambda *a, **k: None)   # puerto real tras el bind
    p = srv.server_address[1]
    srv.RequestHandlerClass = manejador(st, p)
    return srv, st, f"http://127.0.0.1:{p}/?t={st.token}"


def servir(abrir: bool = True, puerto: int = 0) -> None:
    srv, st, url = crear_servidor(puerto)
    print(f"Agente IA — panel local (solo tu equipo): {url}\nCtrl+C para salir.", flush=True)
    if not st.aislado:
        print("Aviso: bubblewrap no disponible: la ejecución de código está desactivada "
              "(sudo apt install bubblewrap para activarla).", flush=True)
    if abrir:
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()


PAGINA = r"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Agente IA</title><style>
:root{--bg:#fff;--fg:#1d2330;--mut:#5b6475;--bd:#d9dde6;--ac:#2f5bd8;--card:#f6f7fb;--me:#2f5bd8;--bot:#eef0f6}
@media(prefers-color-scheme:dark){:root{--bg:#14171f;--fg:#e8eaf0;--mut:#9aa3b5;--bd:#2a3040;--ac:#7aa2ff;--card:#1c2030;--me:#3b5fc4;--bot:#232838}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,sans-serif}
header{display:flex;gap:6px;flex-wrap:wrap;align-items:center;padding:10px 16px;border-bottom:1px solid var(--bd);position:sticky;top:0;background:var(--bg);z-index:2}
header b{margin-right:8px}nav button{background:none;color:var(--fg);border:0;padding:6px 10px;border-radius:8px;cursor:pointer;font:inherit}
nav button.on{background:var(--card);color:var(--ac);font-weight:600}main{max-width:820px;margin:0 auto;padding:14px 16px 90px}
.card{background:var(--card);border:1px solid var(--bd);border-radius:10px;padding:12px;margin:10px 0}
textarea,input,select{width:100%;padding:8px;border:1px solid var(--bd);border-radius:8px;background:var(--bg);color:var(--fg);font:inherit}
button.p{background:var(--ac);color:#fff;border:0;border-radius:8px;padding:8px 14px;font:inherit;cursor:pointer}
button.s{background:var(--card);color:var(--fg);border:1px solid var(--bd);border-radius:8px;padding:7px 12px;font:inherit;cursor:pointer}
button:disabled{opacity:.5}.mut{color:var(--mut);font-size:.9rem}.fila{display:flex;gap:8px;align-items:center;flex-wrap:wrap}.fila>.grow{flex:1;min-width:140px}
.m{padding:8px 12px;border-radius:12px;margin:8px 0;white-space:pre-wrap;word-wrap:break-word;max-width:92%}.m.user{background:var(--me);color:#fff;margin-left:auto}.m.assistant{background:var(--bot)}
details{font-size:.85rem;color:var(--mut);margin-top:6px}pre{white-space:pre-wrap;word-wrap:break-word;margin:0}label{display:block;margin-top:8px}
.item{display:flex;justify-content:space-between;gap:8px;padding:6px 0;border-bottom:1px solid var(--bd)}.item:last-child{border:0}
#entrada{position:fixed;bottom:0;left:0;right:0;background:var(--bg);border-top:1px solid var(--bd);padding:10px 16px}#entrada .fila{max-width:820px;margin:0 auto}
</style></head><body>
<header><b>Agente IA</b><nav id="nav"></nav></header><main>
<div id="aviso" class="card" hidden></div>
<section id="t-chat"><div class="fila"><select id="convs" class="grow"></select>
<button class="s" onclick="nueva()">Nueva</button><button class="s" onclick="exportar()">Exportar</button><button class="s" onclick="borrarConv()">Borrar</button></div>
<div id="msgs"></div><div id="pensando" class="mut"></div></section>
<section id="t-docs" hidden><div class="card"><b>Tus documentos</b><div class="mut">Sube notas, textos, código o PDF. El asistente los consulta cuando lo necesita. Todo queda en este equipo.</div>
<input id="fdoc" type="file" style="margin-top:8px"><button class="p" style="margin-top:8px" onclick="subirDoc()">Añadir</button></div><div id="docs" class="card"></div></section>
<section id="t-mem" hidden><div class="card"><b>Lo que recuerdo de ti</b><div class="mut">Hechos duraderos que el asistente anotó de tus conversaciones. Tú decides qué se queda.</div>
<div id="hechos"></div><button class="s" style="margin-top:8px" onclick="borrarMem(null)">Borrar todo</button></div></section>
<section id="t-esc" hidden><div class="card"><b>Escuela de programación</b><div id="esc" class="mut"></div>
<label>Ejercicios a practicar <input id="nej" type="number" min="1" max="15" value="3" style="width:90px"></label>
<button class="p" style="margin-top:8px" onclick="escuela()">Practicar</button></div><div class="card"><pre id="resesc" class="mut">Aún no hay nada.</pre></div></section>
<section id="t-apr" hidden><div class="card"><b>Aprendizaje autónomo</b><div class="mut">El agente estudia repositorios públicos de GitHub y prueba su código en una sandbox. Requiere bubblewrap.</div>
<div id="apr" style="margin:8px 0"></div><div class="fila"><input id="nci" type="number" min="1" max="10" value="2" style="width:90px"><button class="p" onclick="ciclos()">Ejecutar ciclos</button></div></div>
<div class="card"><b>Lecciones recientes</b><pre id="lec" class="mut"></pre></div><div class="card"><pre id="resapr" class="mut"></pre></div></section>
<section id="t-aj" hidden><div class="card"><div class="mut">Modelo: Ollama local o una API compatible con OpenAI (nivel gratuito). Las claves se guardan solo en tu equipo, con permisos privados.</div>
<label>URL de la API <input id="url" placeholder="https://api.x.ai/v1"></label><label>Modelo <input id="mod"></label><label>Modelo capaz (opcional; solo se usa si el barato falla) <input id="cap"></label>
<label>Modelo de Ollama (alternativa local) <input id="oll" placeholder="qwen3:4b"></label>
<label>Clave de API <input id="key" type="password" autocomplete="off"></label>
<label>Audio — modelo Whisper de la API (opcional) <input id="stt" placeholder="p. ej. el de tu proveedor"></label>
<label>Audio — archivo de whisper.cpp (opcional) <input id="wsp" placeholder="/ruta/ggml-small.bin"></label>
<label>Token de GitHub (opcional, sube el límite de peticiones) <input id="gh" type="password" autocomplete="off"></label>
<label><input id="sin" type="checkbox" style="width:auto"> Permitir ejecutar código sin aislamiento de red (no recomendado)</label>
<div class="fila" style="margin-top:8px"><button class="p" onclick="guardar()">Guardar</button><button class="s" onclick="guardar('clave')">Borrar clave</button><button class="s" onclick="guardar('github')">Borrar token GitHub</button></div>
<p class="mut" id="datos"></p></div></section></main>
<div id="entrada"><div class="fila"><button class="s" title="Adjuntar imagen, audio o video" onclick="document.getElementById('fmed').click()">📎</button>
<input id="fmed" type="file" hidden accept="image/*,audio/*,video/*" onchange="adjuntar()"><textarea id="txt" rows="1" class="grow" placeholder="Escribe aquí (Enter envía, Mayús+Enter salto)"></textarea>
<button id="bt" class="p" onclick="enviar()">Enviar</button></div><div id="adj" class="mut" style="max-width:820px;margin:4px auto 0"></div></div>
<script>
const T=new URLSearchParams(location.search).get('t');history.replaceState(null,'','/');
const H={'X-Token':T,'Content-Type':'application/json'};
const api=(p,b)=>fetch(p,{method:b?'POST':'GET',headers:H,body:b?JSON.stringify(b):undefined}).then(r=>r.json());
const $=i=>document.getElementById(i);const TABS=[['chat','Chat'],['docs','Documentos'],['mem','Memoria'],['esc','Escuela'],['apr','Aprendizaje'],['aj','Ajustes']];
let tab='chat',conv=null,adjunto='',ocupado=false,vistoJob=null;
$('nav').innerHTML='';TABS.forEach(([k,n])=>{const b=document.createElement('button');b.textContent=n;b.id='b-'+k;b.onclick=()=>ir(k);$('nav').appendChild(b)});
function ir(k){tab=k;TABS.forEach(([x])=>{$('t-'+x).hidden=x!==k;$('b-'+x).className=x===k?'on':''});$('entrada').hidden=k!=='chat';if(k==='docs')docs();if(k==='mem')mem();ref()}
function el(t,c,x){const e=document.createElement(t);if(c)e.className=c;if(x!==undefined)e.textContent=x;return e}
async function convs(sel){const l=await api('/api/conversaciones');const s=$('convs');s.innerHTML='';const o0=el('option','','— conversación nueva —');o0.value='';s.appendChild(o0);
l.forEach(c=>{const o=el('option','',c.titulo+' ('+c.n+')');o.value=c.id;s.appendChild(o)});s.value=sel||'';}
$('convs').onchange=()=>{conv=$('convs').value||null;cargar()};
async function cargar(){const box=$('msgs');box.innerHTML='';if(!conv)return;const ms=await api('/api/conversacion?id='+conv);
ms.forEach(m=>{const d=el('div','m '+m.rol,m.texto);if(m.pasos&&m.pasos.length){const dt=el('details');dt.appendChild(el('summary','','Cómo lo resolvió'));dt.appendChild(el('pre','',m.pasos.join('\n')));d.appendChild(dt)}box.appendChild(d)});window.scrollTo(0,document.body.scrollHeight)}
function nueva(){conv=null;$('convs').value='';$('msgs').innerHTML=''}
async function borrarConv(){if(!conv||!confirm('¿Borrar esta conversación?'))return;await api('/api/conversacion/borrar',{id:+conv});conv=null;await convs();$('msgs').innerHTML=''}
async function exportar(){if(!conv)return;const r=await fetch('/api/exportar?id='+conv,{headers:H});const b=await r.blob();const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='conversacion-'+conv+'.md';a.click()}
function b64(f){return new Promise((ok,no)=>{const r=new FileReader();r.onload=()=>ok(r.result.split(',')[1]);r.onerror=no;r.readAsDataURL(f)})}
async function adjuntar(){const f=$('fmed').files[0];if(!f)return;$('adj').textContent='Subiendo '+f.name+'…';const r=await api('/api/subir',{nombre:f.name,b64:await b64(f)});
if(r.error){$('adj').textContent='Error: '+r.error;adjunto=''}else{adjunto=r.ruta;$('adj').textContent='Adjunto: '+r.ruta+' (el asistente lo verá con su herramienta de imágenes/audio/video)'}$('fmed').value=''}
async function enviar(){const t=$('txt').value.trim();if(!t||ocupado)return;const texto=adjunto?t+'\n[archivo adjunto: '+adjunto+']':t;$('txt').value='';adjunto='';$('adj').textContent='';
const r=await api('/api/chat',{conv:conv?+conv:null,texto});if(!r.ok){alert('Ya hay un trabajo en curso');return}conv=String(r.conv);
$('msgs').appendChild(el('div','m user',texto));await convs(conv);ref()}
$('txt').addEventListener('keydown',e=>{if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();enviar()}});
async function docs(){const l=await api('/api/docs');const b=$('docs');b.innerHTML='';if(!l.length)b.appendChild(el('div','mut','Aún no hay documentos.'));
l.forEach(d=>{const f=el('div','item');f.appendChild(el('span','',d.nombre+' · '+d.trozos+' trozos'));const x=el('button','s','Quitar');x.onclick=async()=>{await api('/api/doc/borrar',{id:d.id});docs()};f.appendChild(x);b.appendChild(f)})}
async function subirDoc(){const f=$('fdoc').files[0];if(!f)return;const r=await api('/api/doc',{nombre:f.name,b64:await b64(f)});if(r.error)alert(r.error);$('fdoc').value='';docs()}
async function mem(){const l=await api('/api/memoria');const b=$('hechos');b.innerHTML='';if(!l.length)b.appendChild(el('div','mut','Aún no recuerdo nada.'));
l.forEach((h,i)=>{const f=el('div','item');f.appendChild(el('span','',h));const x=el('button','s','Borrar');x.onclick=()=>borrarMem(i);f.appendChild(x);b.appendChild(f)})}
async function borrarMem(i){if(i===null&&!confirm('¿Borrar toda la memoria?'))return;await api('/api/memoria/borrar',i===null?{todo:true}:{i});mem()}
async function escuela(){const r=await api('/api/escuela',{n:+$('nej').value});if(!r.ok)alert('Ya hay un trabajo en curso');ref()}
async function ciclos(){const r=await api('/api/ciclos',{n:+$('nci').value});if(!r.ok)alert('Ya hay un trabajo en curso');ref()}
async function guardar(borrar){const b={llm_base_url:$('url').value,llm_model:$('mod').value,llm_model_capaz:$('cap').value,ollama_model:$('oll').value,stt_model:$('stt').value,whisper_model:$('wsp').value,permitir_sin_aislamiento:$('sin').checked};
if($('key').value)b.llm_api_key=$('key').value;if($('gh').value)b.github_token=$('gh').value;if(borrar==='clave')b.borrar_clave=true;if(borrar==='github')b.borrar_github=true;
const r=await api('/api/ajustes',b);$('key').value='';$('gh').value='';if(r.error)alert(r.error);ref(true)}
async function ref(llenar){const s=await api('/api/estado');if(s.error)return;
$('esc').textContent='Nivel '+s.escuela.nivel+' · resueltos '+s.escuela.resueltos+'/'+s.escuela.total;
const a=s.aprendizaje;$('apr').textContent='Ciclo '+a.ciclo+' · repos: '+(Object.entries(a.repos).map(([k,v])=>k+' '+v).join(', ')||'ninguno')+' · lecciones: '+a.lecciones;$('lec').textContent=a.recientes.join('\n')||'—';
if(llenar||!$('url').dataset.l){$('url').dataset.l=1;$('url').value=s.ajustes.llm_base_url;$('mod').value=s.ajustes.llm_model;$('cap').value=s.ajustes.llm_model_capaz;$('oll').value=s.ajustes.ollama_model;$('stt').value=s.ajustes.stt_model;$('wsp').value=s.ajustes.whisper_model;$('sin').checked=s.ajustes.permitir_sin_aislamiento;$('key').placeholder=s.ajustes.tiene_clave?'(guardada; vacío = no cambiar)':'(sin clave)';$('gh').placeholder=s.ajustes.tiene_github?'(guardado)':'(opcional)'}
$('datos').textContent='Datos en: '+s.datos;const av=[];if(!s.modelo)av.push('Falta configurar un modelo (pestaña Ajustes).');
if(s.sin_ejecucion)av.push('Ejecución de código desactivada: instala bubblewrap (sudo apt install bubblewrap).');$('aviso').hidden=!av.length;$('aviso').textContent=av.join(' ');
const j=s.job;ocupado=j.estado==='ejecutando';$('bt').disabled=ocupado;$('pensando').textContent=ocupado&&j.nombre==='chat'?'Pensando… '+(s.pasos.slice(-1)[0]||''):'';
const txt=typeof j.resultado==='string'?j.resultado:JSON.stringify(j.resultado,null,1);
if(j.nombre==='escuela'&&j.estado!=='libre')$('resesc').textContent=ocupado?'Practicando… (puede tardar)':txt;
if(j.nombre==='aprendizaje'&&j.estado!=='libre')$('resapr').textContent=ocupado?'Estudiando repositorios… (puede tardar)':txt;
const id=j.nombre+(j.fin||j.inicio);if(!ocupado&&j.estado!=='libre'&&j.nombre==='chat'&&vistoJob!==id){vistoJob=id;await convs(conv);if(conv)cargar()}
if(ocupado&&j.nombre==='chat')vistoJob=null}
convs().then(()=>ir('chat'));setInterval(()=>{if(ocupado||tab==='chat')ref()},2500);
</script></body></html>"""
