"""LLM local opcional y gratuito. Dos vías: Ollama, o cualquier servidor compatible con la API de OpenAI
(llama.cpp, LM Studio, vLLM...). Sin ninguno, el agente usa plantillas de respaldo."""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request

from config import Config

THINK = re.compile(r"<think>.*?(?:</think>|$)", re.S)   # también si el recorte de tokens dejó el bloque sin cerrar
_dormir = time.sleep                                     # sustituible en pruebas
ultimo_error = ""                                        # motivo legible del último fallo (para decírselo al usuario)
REINTENTABLES = (429, 500, 502, 503, 504)


def _espera(retry_after: str | None, intento: int, tope: float) -> float:
    """Segundos a esperar: respeta Retry-After (numérico) y, si no viene, retroceso exponencial 1, 2, 4…"""
    try:
        if retry_after is not None:
            return max(0.0, min(float(retry_after), tope))
    except ValueError:
        pass
    return min(2.0 ** intento, tope)


def _post(req: urllib.request.Request, cfg: Config) -> dict:
    """POST con reintentos ante límites de cupo (429) y fallos temporales del servidor. Los niveles gratuitos limitan
    por minuto: esperar unos segundos suele bastar y evita perder el turno entero."""
    global ultimo_error
    for intento in range(cfg.llm_reintentos + 1):
        try:
            with urllib.request.urlopen(req, timeout=cfg.llm_timeout_s) as r:
                ultimo_error = ""
                return json.load(r)
        except urllib.error.HTTPError as e:
            ultimo_error = {429: "límite de uso del proveedor (429): espera un poco o usa otro modelo",
                            401: "clave rechazada (401)", 403: "acceso denegado (403)", 404: "URL o modelo no encontrado (404)"
                            }.get(e.code, f"el servidor respondió {e.code}")
            if e.code in REINTENTABLES and intento < cfg.llm_reintentos:
                _dormir(_espera(e.headers.get("Retry-After") if e.headers else None, intento, cfg.llm_espera_max_s))
                continue
            raise
        except urllib.error.URLError as e:
            ultimo_error = "no se pudo conectar con el modelo"
            if isinstance(e.reason, TimeoutError) or intento >= cfg.llm_reintentos:
                raise
            _dormir(_espera(None, intento, cfg.llm_espera_max_s))
    raise RuntimeError("inalcanzable")


def available(cfg: Config) -> bool:
    return bool(cfg.llm_base_url or cfg.ollama_model)


def _headers(cfg: Config) -> dict:
    h = {"Content-Type": "application/json"}
    if cfg.llm_api_key:
        h["Authorization"] = "Bearer " + cfg.llm_api_key
    return h


def _a_ollama(m: dict) -> dict:
    """Ollama no usa content=[{type:image_url}]: separa el texto y pasa las imágenes en base64 en `images`."""
    c = m.get("content")
    if not isinstance(c, list):
        return dict(m)
    texto = " ".join(p.get("text", "") for p in c if p.get("type") == "text")
    imgs = [p["image_url"]["url"].split(",", 1)[-1] for p in c if p.get("type") == "image_url"]
    return {"role": m["role"], "content": texto, "images": imgs}


def chat(cfg: Config, messages: list[dict], max_tokens: int = 700, modelo: str | None = None) -> str | None:
    """Conversación con historial (system/user/assistant). None si no hay modelo o falla.
    `modelo` sustituye al modelo por defecto (lo usa el enrutador para el nivel capaz)."""
    if not available(cfg):
        return None
    try:
        if cfg.llm_base_url:
            body = {"model": modelo or cfg.llm_model, "messages": messages, "temperature": 0.2, "max_tokens": max_tokens}
            req = urllib.request.Request(cfg.llm_base_url.rstrip("/") + "/chat/completions",
                                         data=json.dumps(body).encode(), headers=_headers(cfg))
            text = _post(req, cfg)["choices"][0]["message"]["content"]
        else:
            msgs = [_a_ollama(m) for m in messages]
            usado = modelo or cfg.ollama_model
            if usado.startswith("qwen3") and msgs[-1]["role"] == "user":
                msgs[-1]["content"] += " /no_think"
            body = {"model": usado, "messages": msgs, "stream": False,
                    "options": {"temperature": 0.2, "num_predict": max_tokens}}
            req = urllib.request.Request("http://127.0.0.1:11434/api/chat", data=json.dumps(body).encode(),
                                         headers={"Content-Type": "application/json"})
            text = _post(req, cfg)["message"]["content"]
        return THINK.sub("", text).strip() or None
    except Exception as e:
        global ultimo_error
        ultimo_error = ultimo_error or f"respuesta inesperada del modelo ({type(e).__name__})"
        return None


def _openai_compatible(cfg: Config, prompt: str, max_tokens: int) -> str:
    body = json.dumps({"model": cfg.llm_model, "messages": [{"role": "user", "content": prompt}],
                       "temperature": 0.2, "max_tokens": max_tokens}).encode()
    req = urllib.request.Request(cfg.llm_base_url.rstrip("/") + "/chat/completions", data=body,
                                 headers=_headers(cfg))
    with urllib.request.urlopen(req, timeout=cfg.llm_timeout_s) as r:
        return json.load(r)["choices"][0]["message"]["content"]


def _ollama(cfg: Config, prompt: str, max_tokens: int) -> str:
    if cfg.ollama_model.startswith("qwen3"):
        prompt += " /no_think"          # Qwen3: desactiva el modo de razonamiento largo (lento en CPU)
    body = json.dumps({"model": cfg.ollama_model, "prompt": prompt, "stream": False,
                       "options": {"temperature": 0.2, "num_predict": max_tokens}}).encode()
    req = urllib.request.Request("http://127.0.0.1:11434/api/generate", data=body,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=cfg.llm_timeout_s) as r:
        return json.load(r).get("response", "")


def complete(cfg: Config, prompt: str, max_tokens: int = 600) -> str | None:
    """Respuesta del modelo local, o None si no hay modelo o falla (el agente nunca depende de él)."""
    if not available(cfg):
        return None
    try:
        text = _openai_compatible(cfg, prompt, max_tokens) if cfg.llm_base_url else _ollama(cfg, prompt, max_tokens)
        return THINK.sub("", text).strip() or None
    except Exception:
        return None


def explain(cfg: Config, prompt: str, fallback: str) -> str:
    return complete(cfg, prompt) or fallback
