"""Capacidades modulares por etapas. Cada una declara sus requisitos gratuitos y se
desbloquea solo cuando la etapa anterior ha acumulado experiencia suficiente.

Para añadir una capacidad nueva: crea una subclase de Capability y regístrala en REGISTRY.
"""
from __future__ import annotations

import importlib.util
import shutil
import subprocess
from pathlib import Path

from config import Config
from db import DB


class Capability:
    name = "base"
    stage = 0
    bins: tuple = ()      # ejecutables necesarios (p. ej. ffmpeg)
    modules: tuple = ()   # módulos Python necesarios (p. ej. PIL)
    install_hint = ""

    def unlocked(self, cfg: Config, db: DB) -> bool:
        return True

    def missing(self) -> list[str]:
        miss = [b for b in self.bins if not shutil.which(b)]
        miss += [m for m in self.modules if importlib.util.find_spec(m) is None]
        return miss

    def run(self, cfg: Config, db: DB, cycle: int) -> str:
        raise NotImplementedError


class CodeAnalysis(Capability):
    name, stage = "analisis_codigo", 1  # ya integrado en el bucle principal

    def run(self, cfg, db, cycle):
        return "activa (análisis estático + pruebas en sandbox)"


class ImageCards(Capability):
    """Etapa 2: genera tarjetas PNG con lo aprendido (Pillow, gratis). Punto de enganche futuro:
    stable-diffusion.cpp / ComfyUI / diffusers en local para imágenes generativas."""
    name, stage = "imagenes", 2
    modules = ("PIL",)
    install_hint = "pip install pillow"

    def unlocked(self, cfg, db):
        return db.done_count() >= cfg.stage2_after

    def run(self, cfg, db, cycle):
        from PIL import Image, ImageDraw
        img = Image.new("RGB", (800, 450), (24, 28, 40))
        d = ImageDraw.Draw(img)
        d.text((30, 25), f"Agente educativo - ciclo {cycle}", fill=(255, 255, 255))
        d.text((30, 60), f"Repos analizados: {db.done_count()}", fill=(180, 220, 255))
        y = 100
        for cat, n in db.lesson_counts()[:8]:
            d.rectangle((30, y, 30 + min(n * 25, 600), y + 18), fill=(90, 160, 255))
            d.text((40, y + 3), f"{cat}: {n}", fill=(0, 0, 0))
            y += 30
        path = cfg.outputs_dir / "imagenes" / f"tarjeta_{cycle:06d}.png"
        img.save(path)
        return f"imagen creada: {path.name}"


class VideoSlideshow(Capability):
    """Etapa 3: une las tarjetas en un video con ffmpeg (gratis)."""
    name, stage = "video", 3
    bins = ("ffmpeg",)
    install_hint = "sudo apt install ffmpeg"

    def unlocked(self, cfg, db):
        return db.done_count() >= cfg.stage3_after

    def run(self, cfg, db, cycle):
        imgs = sorted((cfg.outputs_dir / "imagenes").glob("*.png"))
        if len(imgs) < 2:
            return "esperando al menos 2 imágenes"
        lst = cfg.outputs_dir / "video" / "lista.txt"
        lines = []
        for p in imgs:
            lines += [f"file '{p}'", "duration 1"]
        lines.append(f"file '{imgs[-1]}'")
        lst.write_text("\n".join(lines))
        out = cfg.outputs_dir / "video" / "resumen.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                        "-vf", "format=yuv420p", str(out)], check=True, timeout=300)
        return f"video actualizado con {len(imgs)} imágenes"


REGISTRY: list[Capability] = [CodeAnalysis(), ImageCards(), VideoSlideshow()]


def run_capabilities(cfg: Config, db: DB, cycle: int, log) -> list[str]:
    report = []
    for cap in REGISTRY:
        if cap.stage == 1 or not cap.unlocked(cfg, db):
            continue
        miss = cap.missing()
        if miss:
            msg = f"{cap.name}: faltan {miss}. Instala con: {cap.install_hint}"
            if db.kv_get(f"warn:{cap.name}") != "1":  # avisa solo una vez
                db.add_lesson(cycle, "-", "capacidad", msg)
                db.kv_set(f"warn:{cap.name}", 1)
            report.append(msg)
            continue
        try:
            report.append(f"{cap.name}: {cap.run(cfg, db, cycle)}")
        except Exception as e:  # una capacidad rota nunca detiene el bucle
            log.exception("Capacidad %s falló", cap.name)
            report.append(f"{cap.name}: error {type(e).__name__}")
    return report
