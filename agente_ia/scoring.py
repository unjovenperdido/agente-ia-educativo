"""Criterios objetivos para priorizar repositorios (0-100)."""
from __future__ import annotations

import math
from datetime import datetime, timezone

from config import Config


def score_repo(r: dict, topic: str, cfg: Config) -> float:
    # Popularidad: escala logarítmica (100k estrellas ~ máximo)
    stars = min(math.log10(max(r["stars"], 1)) / 5, 1.0) * 35

    # Actividad reciente: 25 puntos si se actualizó hoy, 0 si pasó el máximo de días
    try:
        pushed = datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00"))
        days = (datetime.now(timezone.utc) - pushed).days
    except Exception:
        days = cfg.max_age_days
    recency = max(0.0, 1 - days / cfg.max_age_days) * 25

    # Licencia abierta permitida
    lic = 15.0 if r.get("license") in cfg.allowed_licenses else 0.0

    # Tamaño razonable (evita repos gigantes)
    size = 10.0 if r["size_kb"] / 1024 <= cfg.max_repo_mb else 0.0

    # Relevancia: fracción de palabras del tema presentes en nombre/descripción
    text = f"{r['full_name']} {r.get('description') or ''}".lower()
    words = [w for w in topic.lower().split() if w]
    rel = 15.0 * (sum(w in text for w in words) / len(words)) if words else 0.0

    return round(stars + recency + lic + size + rel, 2)


def passes_hard_filters(r: dict, cfg: Config) -> bool:
    """Filtros duros: se descartan antes de entrar a la cola."""
    return (r.get("license") in cfg.allowed_licenses
            and r["stars"] >= cfg.min_stars
            and r["size_kb"] / 1024 <= cfg.max_repo_mb)
