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

import hmac
import json
import os
import secrets
import shutil
import subprocess
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from config import Config
from db import DB

MAX_BODY = 20_000
CAMPOS = ("llm_base_url", "llm_model", "ollama_model")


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
                self.job = {"estado": "listo", "nombre": nombre, "resultado": res}
            except Exception as e:      # el panel nunca debe caerse por un fallo del modelo o de una herramienta
                self.job = {"estado": "error", "nombre": nombre, "resultado": f"{type(e).__name__}: {e}"}
        threading.Thread(target=correr, daemon=True).start()
        return True


def resumen(st: Estado) -> dict:
    cfg = st.cfg()
    import escuela
    from curriculo import EJERCICIOS
    p = escuela.progreso(DB(cfg.db_path))
    a = st.ajustes
    return {"job": st.job, "aislado": st.aislado, "sin_ejecucion": cfg.sin_ejecucion,
            "modelo": bool(cfg.llm_base_url or cfg.ollama_model),
            "ajustes": {"llm_base_url": a.get("llm_base_url", ""), "llm_model": a.get("llm_model", ""),
                        "ollama_model": a.get("ollama_model", ""), "tiene_clave": bool(a.get("llm_api_key")),
                        "permitir_sin_aislamiento": bool(a.get("permitir_sin_aislamiento"))},
            "escuela": {"nivel": escuela.nivel_desbloqueado(p),
                        "resueltos": sum(1 for v in p.values() if v.get("resuelto")), "total": len(EJERCICIOS)},
            "datos": str(cfg.base_dir)}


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
            if not self._host_ok():
                return self._json(403, {"error": "host no permitido"})
            ruta, _, q = self.path.partition("?")
            if ruta == "/":
                t = dict(x.split("=", 1) for x in q.split("&") if "=" in x).get("t")
                if not self._token_ok(t):
                    return self._send(403, "Abre la dirección completa que mostró el programa.".encode(), "text/plain; charset=utf-8")
                return self._send(200, PAGINA.encode(), "text/html; charset=utf-8")
            if ruta == "/api/estado" and self._token_ok(self.headers.get("X-Token")):
                return self._json(200, resumen(st))
            self._json(404, {"error": "no encontrado"})

        def do_POST(self):
            if not self._host_ok() or not self._token_ok(self.headers.get("X-Token")):
                return self._json(403, {"error": "no autorizado"})
            try:
                n = int(self.headers.get("Content-Length", "0"))
                if n > MAX_BODY:
                    return self._json(413, {"error": "petición demasiado grande"})
                datos = json.loads(self.rfile.read(n) or b"{}")
                if not isinstance(datos, dict):
                    raise ValueError
            except ValueError:
                return self._json(400, {"error": "JSON inválido"})
            if self.path == "/api/tarea":
                texto = str(datos.get("texto", "")).strip()[:2000]
                if not texto:
                    return self._json(400, {"error": "escribe una tarea"})
                return self._json(200, {"ok": st.lanzar("tarea", lambda: hacer_tarea(st, texto))})
            if self.path == "/api/escuela":
                n_ej = int(datos.get("n", 3)) if str(datos.get("n", 3)).isdigit() else 3
                return self._json(200, {"ok": st.lanzar("escuela", lambda: hacer_escuela(st, n_ej))})
            if self.path == "/api/ajustes":
                a = dict(st.ajustes)
                for k in CAMPOS:
                    if k in datos:
                        a[k] = str(datos[k]).strip()[:200]
                if datos.get("llm_api_key"):
                    a["llm_api_key"] = str(datos["llm_api_key"]).strip()[:300]
                if datos.get("borrar_clave"):
                    a.pop("llm_api_key", None)
                if "permitir_sin_aislamiento" in datos:
                    a["permitir_sin_aislamiento"] = bool(datos["permitir_sin_aislamiento"])
                url = a.get("llm_base_url", "")
                if url and not url.startswith(("https://", "http://127.0.0.1", "http://localhost")):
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


PAGINA = """<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Agente IA</title><style>
:root{--bg:#fff;--fg:#1d2330;--mut:#5b6475;--bd:#d9dde6;--ac:#2f5bd8;--card:#f6f7fb}
@media(prefers-color-scheme:dark){:root{--bg:#14171f;--fg:#e8eaf0;--mut:#9aa3b5;--bd:#2a3040;--ac:#7aa2ff;--card:#1c2030}}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,sans-serif}
main{max-width:760px;margin:0 auto;padding:16px}h1{font-size:1.4rem}h2{font-size:1.1rem;margin-top:1.6rem}
.card{background:var(--card);border:1px solid var(--bd);border-radius:10px;padding:14px;margin:10px 0}
textarea,input{width:100%;box-sizing:border-box;padding:8px;border:1px solid var(--bd);border-radius:8px;background:var(--bg);color:var(--fg);font:inherit}
button{background:var(--ac);color:#fff;border:0;border-radius:8px;padding:9px 16px;font:inherit;cursor:pointer;margin-top:8px}
button:disabled{opacity:.5}.mut{color:var(--mut);font-size:.9rem}pre{white-space:pre-wrap;word-wrap:break-word}
label{display:block;margin-top:8px}</style></head><body><main>
<h1>Agente IA <span class="mut">· local y gratuito</span></h1><div id="aviso" class="card" hidden></div>
<h2>Pídele una tarea</h2><div class="card"><textarea id="tarea" rows="3" placeholder="Ej.: busca en la web qué es X y resúmelo"></textarea>
<button id="bt" onclick="tarea()">Enviar</button></div>
<h2>Escuela de programación</h2><div class="card"><div id="esc" class="mut"></div>
<label>Ejercicios a practicar <input id="nej" type="number" min="1" max="15" value="3" style="width:80px"></label>
<button onclick="escuela()">Practicar</button></div>
<h2>Resultado</h2><div class="card"><pre id="res" class="mut">Aún no hay nada.</pre></div>
<h2>Ajustes del modelo</h2><div class="card"><div class="mut">Usa Ollama local o una API compatible con OpenAI (nivel gratuito). La clave se guarda solo en tu equipo.</div>
<label>URL de la API <input id="url" placeholder="https://api.x.ai/v1"></label>
<label>Modelo <input id="mod"></label><label>Modelo de Ollama (alternativa local) <input id="oll" placeholder="qwen3:4b"></label>
<label>Clave de API <input id="key" type="password" autocomplete="off" placeholder="(vacío = no cambiar)"></label>
<label><input id="sin" type="checkbox" style="width:auto"> Permitir ejecutar código sin aislamiento de red (no recomendado)</label>
<button onclick="guardar()">Guardar</button> <button onclick="guardar(true)" style="background:#a33">Borrar clave</button></div>
<p class="mut" id="datos"></p></main><script>
const T=new URLSearchParams(location.search).get('t');history.replaceState(null,'','/');
const api=(p,b)=>fetch(p,{method:b?'POST':'GET',headers:{'X-Token':T,'Content-Type':'application/json'},body:b?JSON.stringify(b):undefined}).then(r=>r.json());
const $=i=>document.getElementById(i);
async function ref(){const s=await api('/api/estado');if(s.error)return;
$('esc').textContent=`Nivel ${s.escuela.nivel} · resueltos ${s.escuela.resueltos}/${s.escuela.total}`;
$('url').value=s.ajustes.llm_base_url;$('mod').value=s.ajustes.llm_model;$('oll').value=s.ajustes.ollama_model;
$('sin').checked=s.ajustes.permitir_sin_aislamiento;$('key').placeholder=s.ajustes.tiene_clave?'(guardada; vacío = no cambiar)':'(sin clave)';
$('datos').textContent='Datos en: '+s.datos;const av=[];
if(!s.modelo)av.push('Falta configurar un modelo (Ajustes).');
if(s.sin_ejecucion)av.push('Ejecución de código desactivada: instala bubblewrap (sudo apt install bubblewrap).');
$('aviso').hidden=!av.length;$('aviso').textContent=av.join(' ');
const j=s.job;$('bt').disabled=j.estado==='ejecutando';
if(j.estado==='ejecutando')$('res').textContent='Trabajando… (puede tardar con modelos locales)';
else if(j.estado!=='libre')$('res').textContent=typeof j.resultado==='string'?j.resultado:JSON.stringify(j.resultado,null,1);}
async function tarea(){const t=$('tarea').value.trim();if(!t)return;const r=await api('/api/tarea',{texto:t});if(!r.ok)alert('Ya hay un trabajo en curso');ref()}
async function escuela(){const r=await api('/api/escuela',{n:+$('nej').value});if(!r.ok)alert('Ya hay un trabajo en curso');ref()}
async function guardar(borrar){const b={llm_base_url:$('url').value,llm_model:$('mod').value,ollama_model:$('oll').value,permitir_sin_aislamiento:$('sin').checked};
if($('key').value)b.llm_api_key=$('key').value;if(borrar===true)b.borrar_clave=true;const r=await api('/api/ajustes',b);$('key').value='';
if(r.error)alert(r.error);ref()}
ref();setInterval(ref,3000);</script></body></html>"""
