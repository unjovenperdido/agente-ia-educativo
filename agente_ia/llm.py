"""LLM local opcional y gratuito. Dos vías: Ollama, o cualquier servidor compatible con la API de OpenAI
(llama.cpp, LM Studio, vLLM...). Sin ninguno, el agente usa plantillas de respaldo."""
from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.request

from config import Config

THINK = re.compile(r"<think>.*?(?:</think>|$)", re.S)   # también si el recorte de tokens dejó el bloque sin cerrar
_dormir = time.sleep                                     # sustituible en pruebas
ultimo_error = ""                                        # motivo legible del último fallo (para decírselo al usuario)
REINTENTABLES = (429, 500, 502, 503, 504)
USO = {"ok": 0, "fallo": 0, "sin_modelo": 0}              # llamadas desde que arrancó el proceso
ultimo_modelo = ""                                       # modelo que respondió por última vez


def _contar(clave: str) -> None:
    USO[clave] += 1


def resumen_uso() -> str:
    t = f"Modelo: {USO['ok']} respuestas del modelo, {USO['fallo']} fallos (se usó plantilla), {USO['sin_modelo']} sin modelo configurado"
    return t + (f"; último modelo: {ultimo_modelo}" if ultimo_modelo else "") + (f"; último error: {ultimo_error}" if ultimo_error and USO["fallo"] else "")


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
            cuerpo = ""
            try:
                cuerpo = e.read(300).decode("utf-8", "replace") if hasattr(e, "read") and e.fp is not None else ""
            except Exception:
                pass
            detalle = re.sub(r"\s+", " ", re.sub(r"(?i)(bearer\s+)\S+|(api[_-]?key[\"'=: ]+)\S+", r"\1\2[oculto]", cuerpo))[:160]
            ultimo_error = {429: "límite de uso del proveedor (429): espera un poco o usa otro modelo",
                            401: "clave rechazada (401)", 403: "acceso denegado (403)", 404: "URL o modelo no encontrado (404)"
                            }.get(e.code, f"el servidor respondió {e.code}") + (f" · {detalle}" if detalle and e.code in (400, 403, 404) else "")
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
    # Algunos proveedores (detrás de Cloudflare) rechazan con 403 el User-Agent por defecto de Python
    h = {"Content-Type": "application/json", "User-Agent": "agente-ia-educativo/1.0 (+https://github.com/unjovenperdido/agente-ia-educativo)",
         "Accept": "application/json"}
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
    global ultimo_modelo, ultimo_error
    ultimo_error = ""
    if not available(cfg):
        _contar("sin_modelo")
        return None
    try:
        if cfg.llm_base_url:
            usado = modelo or cfg.llm_model
            body = {"model": usado, "messages": messages, "temperature": 0.2, "max_tokens": max_tokens}
            esfuerzo = os.environ.get("LLM_REASONING_EFFORT", "").strip().lower()
            if esfuerzo not in ("low", "medium", "high"):
                esfuerzo = "low" if ("gpt-oss" in usado and "groq.com" in cfg.llm_base_url) else ""
            if esfuerzo:
                body["reasoning_effort"] = esfuerzo          # los modelos de razonamiento gastan tokens «pensando»
            text, motivo = "", ""
            for tokens in (max_tokens, min(4096, max_tokens * 4)):
                body["max_tokens"] = tokens
                req = urllib.request.Request(cfg.llm_base_url.rstrip("/") + "/chat/completions",
                                             data=json.dumps(body).encode(), headers=_headers(cfg))
                eleccion = _post(req, cfg)["choices"][0]
                text = eleccion["message"].get("content") or ""
                motivo = eleccion.get("finish_reason") or ""
                if text.strip() or motivo != "length" or tokens >= 4096:
                    break                                    # con respuesta, o sin remedio: no se insiste
            if not text.strip():
                ultimo_error = ("el modelo gastó todos los tokens razonando y no dejó respuesta" if motivo == "length"
                                else f"el modelo devolvió una respuesta vacía (finish_reason={motivo or 'n/d'})")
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
        limpio = THINK.sub("", text).strip() or None
        if limpio:
            _contar("ok")
            ultimo_modelo = modelo or (cfg.llm_model if cfg.llm_base_url else cfg.ollama_model)
        else:
            _contar("fallo")
        return limpio
    except Exception as e:
        ultimo_error = ultimo_error or f"respuesta inesperada del modelo ({type(e).__name__})"
        _contar("fallo")
        return None


def complete(cfg: Config, prompt: str, max_tokens: int = 600) -> str | None:
    """Respuesta del modelo, o None si no hay modelo o falla (el agente nunca depende de él).
    Pasa por `chat`: reintentos ante límites de cupo, motivo legible del fallo y recuento de uso."""
    return chat(cfg, [{"role": "user", "content": prompt}], max_tokens)


def explain(cfg: Config, prompt: str, fallback: str) -> str:
    return complete(cfg, prompt) or fallback
