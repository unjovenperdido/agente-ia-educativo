"""Ver imágenes, oír audios y analizar videos, todo gratis:
  - Imágenes: un modelo con visión (Grok/Gemini/Qwen-VL... por API compatible con OpenAI, o Ollama `gemma4:e4b`, `qwen3-vl`, `moondream`).
  - Audio: Whisper — `whisper-cli` (whisper.cpp, con WHISPER_MODEL), o `faster_whisper` (pip), o la API /audio/transcriptions (STT_MODEL).
  - Video: ffmpeg saca unos fotogramas repartidos + el audio; se describen los fotogramas y se transcribe el audio.
ffmpeg corre con los límites de la sandbox (tiempo, memoria, tamaño de archivo). Los resultados son DATOS no confiables."""
from __future__ import annotations

import base64
import json
import shutil
import tempfile
import urllib.request
import uuid
from pathlib import Path

from config import Config
from llm import _headers, chat
from sandbox import run as sandbox_run

MAX_IMG = 4_000_000
MAX_AUDIO_MIN = 30
FOTOGRAMAS = 6


def tipo_imagen(datos: bytes) -> str | None:
    if datos[:8] == b"\x89PNG\r\n\x1a\n":
        return "image/png"
    if datos[:3] == b"\xff\xd8\xff":
        return "image/jpeg"
    if datos[:4] == b"RIFF" and datos[8:12] == b"WEBP":
        return "image/webp"
    if datos[:6] in (b"GIF87a", b"GIF89a"):
        return "image/gif"
    return None


def data_url(ruta: Path) -> str:
    datos = ruta.read_bytes()
    if len(datos) > MAX_IMG:
        raise ValueError("imagen demasiado grande (máx. 4 MB)")
    mime = tipo_imagen(datos)
    if not mime:
        raise ValueError("formato de imagen no reconocido (usa PNG, JPG, WEBP o GIF)")
    return f"data:{mime};base64," + base64.b64encode(datos).decode()


def ver_imagen(cfg: Config, ruta: Path, pregunta: str = "") -> str:
    q = pregunta.strip() or "Describe la imagen con detalle y transcribe cualquier texto visible."
    msgs = [{"role": "user", "content": [{"type": "text", "text": q},
                                         {"type": "image_url", "image_url": {"url": data_url(ruta)}}]}]
    r = chat(cfg, msgs, max_tokens=900)
    return r or "El modelo no respondió. ¿Admite imágenes? (con Ollama prueba gemma4:e4b, qwen3-vl o moondream)."


def _ffmpeg(cfg: Config, args: list[str], cwd: Path):
    exe = shutil.which("ffmpeg")
    if not exe:
        raise RuntimeError("ffmpeg no está instalado (sudo apt install ffmpeg)")
    return sandbox_run([exe, "-hide_banner", "-loglevel", "error", "-nostdin", *args], cwd, cfg)


def duracion(ruta: Path) -> float:
    import subprocess
    exe = shutil.which("ffprobe")
    if not exe:
        raise RuntimeError("ffprobe no está instalado (sudo apt install ffmpeg)")
    r = subprocess.run([exe, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(ruta)],
                       capture_output=True, text=True, timeout=30, stdin=subprocess.DEVNULL)
    try:
        return float(r.stdout.strip())
    except ValueError:
        raise ValueError("no es un audio o video válido")


def _a_wav(cfg: Config, ruta: Path, work: Path) -> Path:
    if duracion(ruta) > MAX_AUDIO_MIN * 60:
        raise ValueError(f"audio demasiado largo (máx. {MAX_AUDIO_MIN} min)")
    shutil.copy2(ruta, work / "entrada")
    r = _ffmpeg(cfg, ["-y", "-i", "entrada", "-vn", "-ac", "1", "-ar", "16000", "salida.wav"], work)
    if r.returncode != 0 or not (work / "salida.wav").exists():
        raise ValueError("no hay audio que transcribir en ese archivo")
    return work / "salida.wav"


def _whisper_cpp(cfg: Config, wav: Path) -> str | None:
    exe = shutil.which("whisper-cli") or shutil.which("whisper-cpp")
    if not (exe and cfg.whisper_model and Path(cfg.whisper_model).is_file()):
        return None
    r = sandbox_run([exe, "-m", str(cfg.whisper_model), "-f", wav.name, "-nt", "-np"], wav.parent, cfg, max_out=200_000,
                    leer=[Path(cfg.whisper_model)])
    return r.stdout.strip() if r.returncode == 0 and r.stdout.strip() else None


def _faster_whisper(wav: Path) -> str | None:
    try:
        from faster_whisper import WhisperModel   # opcional: pip install faster-whisper
    except ImportError:
        return None
    segs, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(str(wav))
    return " ".join(s.text.strip() for s in segs).strip() or None


def _api(cfg: Config, wav: Path) -> str | None:
    if not (cfg.llm_base_url and cfg.stt_model):
        return None
    if wav.stat().st_size > 24_000_000:
        raise ValueError("audio demasiado pesado para la API (24 MB)")
    b = uuid.uuid4().hex
    cuerpo = (f'--{b}\r\nContent-Disposition: form-data; name="model"\r\n\r\n{cfg.stt_model}\r\n'
              f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="a.wav"\r\nContent-Type: audio/wav\r\n\r\n').encode() \
        + wav.read_bytes() + f"\r\n--{b}--\r\n".encode()
    h = _headers(cfg)
    h["Content-Type"] = f"multipart/form-data; boundary={b}"
    req = urllib.request.Request(cfg.llm_base_url.rstrip("/") + "/audio/transcriptions", data=cuerpo, headers=h)
    with urllib.request.urlopen(req, timeout=300) as r:
        return str(json.load(r).get("text", "")).strip() or None


def transcribir(cfg: Config, ruta: Path) -> str:
    with tempfile.TemporaryDirectory(dir=cfg.sandbox_dir) as d:
        wav = _a_wav(cfg, ruta, Path(d))
        for intento in (lambda: _whisper_cpp(cfg, wav), lambda: _faster_whisper(wav), lambda: _api(cfg, wav)):
            try:
                t = intento()
            except Exception as e:
                if isinstance(e, ValueError):
                    raise
                continue
            if t:
                return t
    raise RuntimeError("no hay transcriptor: instala whisper.cpp (y define WHISPER_MODEL), o `pip install faster-whisper`, "
                       "o configura STT_MODEL con una API compatible (p. ej. Groq).")


def analizar_video(cfg: Config, ruta: Path, pregunta: str = "") -> str:
    dur = duracion(ruta)
    n = FOTOGRAMAS if dur > 3 else 3
    partes: list[dict] = []
    with tempfile.TemporaryDirectory(dir=cfg.sandbox_dir) as d:
        work = Path(d)
        shutil.copy2(ruta, work / "video")
        for i in range(n):
            t = dur * (i + 0.5) / n
            _ffmpeg(cfg, ["-y", "-ss", f"{t:.2f}", "-i", "video", "-frames:v", "1", "-vf", "scale=640:-2", f"f{i}.jpg"], work)
            f = work / f"f{i}.jpg"
            if f.exists() and f.stat().st_size > 0:
                partes.append({"type": "image_url", "image_url": {"url": data_url(f)}})
        if not partes:
            raise ValueError("no se pudieron extraer fotogramas del video")
    try:
        audio = transcribir(cfg, ruta)
    except Exception as e:
        audio = f"(sin transcripción: {e})"
    q = (pregunta.strip() or "Resume qué ocurre en el video.") + \
        f"\nSon {len(partes)} fotogramas repartidos en orden por un video de {dur:.0f} s.\nAudio transcrito: {audio[:3000]}"
    r = chat(cfg, [{"role": "user", "content": [{"type": "text", "text": q}, *partes]}], max_tokens=1000)
    return (r or "El modelo no respondió (¿admite imágenes?).") + f"\n\n[Audio transcrito] {audio[:1500]}"
