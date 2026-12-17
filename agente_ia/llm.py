"""LLM local opcional (Ollama, gratis). Si no está disponible, se usa el texto de respaldo."""
from __future__ import annotations

import json
import urllib.request

from config import Config


def _openai_compatible(cfg: Config, prompt: str) -> str:
    """Cualquier servidor local con API estilo OpenAI: llama.cpp, LM Studio, vLLM, Ollama (/v1)..."""
    body = json.dumps({"model": cfg.llm_model, "messages": [{"role": "user", "content": prompt}],
                       "temperature": 0.3}).encode()
    req = urllib.request.Request(cfg.llm_base_url.rstrip("/") + "/chat/completions", data=body,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)["choices"][0]["message"]["content"].strip()


def explain(cfg: Config, prompt: str, fallback: str) -> str:
    if cfg.llm_base_url:
        try:
            return _openai_compatible(cfg, prompt) or fallback
        except Exception:
            return fallback
    if not cfg.ollama_model:
        return fallback
    try:
        body = json.dumps({"model": cfg.ollama_model, "prompt": prompt, "stream": False}).encode()
        req = urllib.request.Request("http://127.0.0.1:11434/api/generate", data=body,
                                     headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r).get("response", "").strip() or fallback
    except Exception:
        return fallback
