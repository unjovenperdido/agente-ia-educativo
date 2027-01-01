"""Configuración central. Todo lo ajustable vive aquí."""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

# "Fuerza" de cada estrategia de prueba: compilar es fácil de aprobar y valida poco; ejecutar pruebas valida mucho.
STRENGTH = {"unittest": 1.0, "pytest": 1.0, "import_smoke": 0.7, "compileall": 0.3}


@dataclass
class Config:
    # --- Rutas (todo el estado vive bajo base_dir) ---
    base_dir: Path = field(
        default_factory=lambda: Path(os.environ.get("AGENTE_HOME", "~/agente_ia_data")).expanduser()
    )

    # --- Modos de seguridad ---
    simulate: bool = True            # True = repos y respuestas de GitHub falsos (sin red)
    execute_untrusted: bool = False  # En modo real, ejecutar código ajeno solo si lo activas
    use_bwrap: bool = False          # Aislamiento extra con bubblewrap (sudo apt install bubblewrap)

    # --- GitHub (API gratuita: 60 req/h sin token, 5000 req/h con token gratuito) ---
    github_token: str | None = field(default_factory=lambda: os.environ.get("GITHUB_TOKEN"))
    topics: list[str] = field(
        default_factory=lambda: ["python cli tool", "web scraping python", "task automation python"]
    )
    min_stars: int = 200
    max_age_days: int = 365
    allowed_licenses: tuple = (
        "MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC", "MPL-2.0", "Unlicense", "GPL-3.0",
    )
    max_repo_mb: int = 50
    http_retries: int = 4            # Reintentos con espera creciente ante fallos de red/5xx
    max_rate_wait_s: int = 300       # Espera máxima por límite de peticiones (en la nube no conviene más)
    sin_red: bool = True             # el código ajeno NO tiene red (ni Internet, ni 127.0.0.1, ni LAN); False = permitirla
    sin_ejecucion: bool = False      # el panel lo activa si no hay aislamiento: nada de ejecutar código del modelo
    install_deps: bool = False       # Crear un venv por repo e instalar requirements.txt (solo wheels)

    # --- Almacenamiento ---
    mantenimiento_cada: int = 25      # cada cuántos ciclos el agente «duerme»: consolida y olvida (0 = nunca)
    escuela_cada: int = 40            # cada cuántos ciclos practica en la Escuela (si hay modelo; 0 = nunca)
    olvido_vida_media_dias: float = 30.0   # sin usarse, el valor de un recuerdo se divide por 2 cada tanto
    olvido_umbral: float = 0.25       # por debajo de este valor se olvida
    olvido_max_recuerdos: int = 5000  # tope de recuerdos propios; al pasarlo se olvidan los de menor valor
    max_disk_mb: int = 1024          # Presupuesto total de disco del agente

    # --- Bucle ---
    queue_low_water: int = 3         # Si hay menos repos pendientes, busca más
    cycle_sleep_s: float = 2.0
    max_attempts: int = 4            # Estrategias de prueba por repo

    # --- Sandbox ---
    sandbox_timeout_s: int = 20
    sandbox_mem_mb: int = 1024
    sandbox_max_procs: int = 64      # procesos nuevos que puede tener a la vez una tarea
    epsilon: float = 0.2             # Probabilidad de explorar una estrategia al azar

    # --- Expansión de capacidades ---
    stage2_after: int = 5            # Repos analizados para desbloquear imágenes
    stage3_after: int = 10           # Repos analizados para desbloquear video
    capability_every: int = 3        # Cada cuántos ciclos se ejecutan las capacidades

    # --- Plugins de análisis estático (opcionales: si la herramienta no está instalada, se omite) ---
    static_tools: bool = True
    static_timeout_s: int = 60

    # --- Arreglos propuestos por LLM (solo si hay LLM; se aceptan únicamente si las pruebas pasan) ---
    llm_fix: bool = True
    max_llm_fixes: int = 1           # por repo: en CPU cada llamada al modelo es lenta
    llm_timeout_s: int = 180
    llm_reintentos: int = 3          # ante 429/5xx: espera (Retry-After) y reintenta
    llm_espera_max_s: float = 30.0   # tope de cada espera
    llm_budget_s: int = 1500         # tiempo total máximo en llamadas al modelo por ejecución (acota el coste en CPU)

    # --- Aprendizaje y planificación ---
    renovar_max: int = 10            # Notas que `--renovar-notas` puede renovar por ejecución (respeta el cupo gratuito)
    renovar_pausa_s: float = 8.0     # Pausa entre notas renovadas
    max_topics: int = 80             # Tope de temas (semillas + temas que el agente descubre por curiosidad)
    digest_every: int = 10           # Cada cuántos ciclos se reescribe PLAYBOOK.md

    # --- LLM opcional y gratuito. Dos opciones locales: Ollama, o cualquier servidor compatible con la API
    # de OpenAI (llama.cpp server, LM Studio, vLLM...). Sin ninguno, el agente usa plantillas. ---
    ollama_model: str | None = field(default_factory=lambda: os.environ.get("OLLAMA_MODEL"))
    llm_base_url: str | None = field(default_factory=lambda: os.environ.get("LLM_BASE_URL"))  # p. ej. http://127.0.0.1:8080/v1
    llm_api_key: str | None = field(default_factory=lambda: os.environ.get("LLM_API_KEY"))  # Groq/OpenRouter/Gemini (nivel gratis)
    stt_model: str | None = field(default_factory=lambda: os.environ.get("STT_MODEL"))        # modelo Whisper de la API (audio)
    whisper_model: str | None = field(default_factory=lambda: os.environ.get("WHISPER_MODEL"))  # archivo .bin de whisper.cpp
    llm_model: str = field(default_factory=lambda: os.environ.get("LLM_MODEL", "local"))
    # Enrutador de dos niveles (idea de NVIDIA NeMo Switchyard): modelo barato por defecto, modelo capaz solo si hace falta
    llm_model_capaz: str | None = field(default_factory=lambda: os.environ.get("LLM_MODEL_CAPAZ") or None)
    ollama_model_capaz: str | None = field(default_factory=lambda: os.environ.get("OLLAMA_MODEL_CAPAZ") or None)
    revisor: bool = field(default_factory=lambda: os.environ.get("LLM_REVISOR", "") == "1")  # el modelo capaz revisa la respuesta final

    @property
    def db_path(self) -> Path: return self.base_dir / "estado.sqlite3"
    @property
    def repos_dir(self) -> Path: return self.base_dir / "repos_tmp"
    @property
    def sandbox_dir(self) -> Path: return self.base_dir / "sandbox"
    @property
    def knowledge_dir(self) -> Path: return self.base_dir / "conocimiento"
    @property
    def journal_dir(self) -> Path: return self.base_dir / "diario"
    @property
    def outputs_dir(self) -> Path: return self.base_dir / "salidas"

    def ensure_dirs(self) -> None:
        for d in (self.base_dir, self.repos_dir, self.sandbox_dir, self.knowledge_dir,
                  self.journal_dir, self.outputs_dir / "imagenes", self.outputs_dir / "video"):
            d.mkdir(parents=True, exist_ok=True)
