"""LLM local opcional (Ollama, gratis). Si no está disponible, se usa el texto de respaldo."""
from __future__ import annotations

import json
import urllib.request

from config import Config


def explain(cfg: Config, prompt: str, fallback: str) -> str:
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
