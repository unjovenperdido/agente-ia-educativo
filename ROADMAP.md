# Hoja de ruta y notas de investigación

Resumen de lo investigado el 17-dic-2026 y de lo que conviene añadir. Se distingue lo **ya implementado**
de lo **pendiente**. Las cifras y nombres de modelos vienen de las fuentes citadas; no los he verificado yo.

## Versiones: Mini, Media y Máxima (decidido el 31-dic-2026)

Las tres comparten **los mismos permisos y controles**: código ajeno solo con aislamiento verificado, sin red por defecto,
notas y memoria como datos (nunca instrucciones), sin claves en el repositorio, nada se publica sin orden expresa.
**Cambia solo la capacidad:**

| | Mini | Media | Máxima |
|---|---|---|---|
| Equipo | 4 GB de RAM | 8–16 GB, sin GPU | 16 GB o más / GPU / servidor |
| Modelo | solo nube gratuita | nube + un modelo local pequeño | local principal, nube de respaldo |
| Versión | **0.3.0** | por decidir | **0.4.0** empieza con el modo servidor |

La 0.3.0 es solo la Mini: notas nuevas y renovables (`--renovar-notas`), preguntar a las notas, temas que siguen dando repositorios.

## 0. Primera ejecución real en GitHub Actions (17-dic-2026)

Funcionó de punta a punta: 39 repos reales estudiados y 1 fallido, con el estado guardado en la rama `estado`.
Los datos mostraron que **los resultados de pruebas no eran fiables**, y por qué:

| Hallazgo | Causa | Corrección |
|---|---|---|
| Casi todos los fallos eran de importación (`conftest`, `No module named`) | Solo se leía `requirements.txt` de la raíz; la mayoría de repos usan `pyproject.toml` o `backend/` | `deps.py` lee `pyproject.toml` (dependencias, extras y grupos de test/dev), `requirements*.txt` y subcarpetas; solo wheels |
| 17 fallos `'X' is not a package` | El "arreglo con stub" creaba `jc.py` ante `No module named 'jc.parsers'` y tapaba el paquete real | El stub solo se crea para módulos de primer nivel que el repo no tiene |
| 69 lecciones de "corrección" con 0 éxitos | Se guardaba la lección aunque el stub fallara | Solo se aprende de arreglos que funcionan |
| 1 repo fallido (`shutil.Error`) | Symlinks rotos en `.claude/skills/*` | La copia conserva los symlinks y el análisis los ignora |
| Temas basura (`python myorg`) | Los nombres propios del repo solo se miraban en la raíz | Se buscan a cualquier profundidad |
| 26 fallos "desconocido" | Categorías sin reconocer | Nuevas: `sin_pruebas`, `importacion`, conftest → `dependencias` |

**Segunda vuelta (20-dic, ciclos 41 a 120, ya con las correcciones anteriores):** `import_smoke` pasó de 49 % a 74 % y los
stubs de 0/29 a 2/16, y `bandit`/`radon` funcionaron con repos reales (31 y 44 lecciones). Pero `pytest` (3/23) y `unittest` (1/20)
seguían fallando por librerías de terceros sin instalar (`django`, `twisted`, `typer`, `numpy`... y solo 5 de 27 eran el propio proyecto).
Causa: muchos repos declaran sus dependencias en Poetry, `setup.py`, `setup.cfg` o `tox.ini`, formatos que no se leían; y los paquetes
en `bindings/python/` o similares no estaban en el `PYTHONPATH`. Corregido en `deps.py` (`setup.py` se lee con `ast`, nunca se ejecuta).
También: `JSONDecodeError` en `ruff` y `bandit` (2 veces cada uno) -> lectura tolerante a texto previo y mensajes de error con detalle.

**Tercera vuelta (ejecución #6, ciclos 121 a 150, con `deps.py` ampliado):** las lecciones de `dependencias` bajaron de 16 a 1 y
quedan solo módulos sueltos (`playwright`, `chainlit`...). Éxito en pruebas reales (`unittest`+`pytest`): 2 de 9 (22 %) frente a
4 de 43 (9 %); la muestra es demasiado pequeña para concluir nada. El 28 % de las instalaciones por lote falló y cayó al modo
una a una (paquetes sin wheel). Nuevo hallazgo: `NO TESTS RAN` (archivos `test*.py` sin pruebas) se contaba como fallo; ahora es
el resultado `sin_pruebas`, no se pide arreglo al modelo y no entra en las estadísticas de estrategias.

Aún sin verificar en la nube: que la instalación de dependencias (por lotes y una a una) funcione con repos reales.
Las cifras de éxito de `unittest` y `pytest` de esa primera ejecución (≈0 %) no deben interpretarse como calidad de los repos.

## 1. Modelos locales gratuitos (para el LLM opcional)

Fuente: [Best Local LLM for Coding 2026 (promptquorum)](https://www.promptquorum.com/local-llms/best-local-llms-for-coding),
una guía de terceros. Las licencias que la guía no indica quedan "sin confirmar".

| Nivel de hardware | Modelo (etiqueta Ollama) | Tamaño | Licencia según la fuente |
|---|---|---|---|
| CPU / 8 GB | `qwen3:8b` (recomendado), `phi4-mini`, `llama3.2:3b` | 2.5–5 GB | sin confirmar |
| Runner de GitHub Actions (CPU, ~16 GB) | `qwen3:4b`, `phi4-mini`, `llama3.2:3b` | 2.5–4 GB | sin confirmar |
| 16 GB | `devstral-small-2`, `qwen3-coder:30b` (MoE, 3.3B activos) | 15–19 GB | Apache 2.0 |
| 24 GB o más | `qwen3.8`, `laguna-xs-2.1`, `codestral:22b` | 13–20 GB | Apache 2.0 / OpenMDW-1.1 / revisar |

- Regla de la fuente: no cuantizar modelos de código por debajo de Q4_K_M; mejor un modelo más pequeño con buena cuantización.
- **Implementado:** el modelo se elige con `OLLAMA_MODEL` (o `LLM_BASE_URL` para llama.cpp/LM Studio/vLLM). En Actions el
  defecto es `qwen3:4b`, y se cambia con la variable `OLLAMA_MODEL` del repositorio.
- **Pendiente:** medir con `--bench` qué modelo arregla más fallos por segundo y elegirlo con un bandido
  (la "selección de modelo" de OpenJarvis). Hoy no hay datos reales: nunca se ha probado con un modelo de verdad.

## 2. Plugins de análisis de Python

Todos gratuitos y de código abierto. **Implementados** como plugins opcionales en `agente_ia/plugins.py`
(si no están instalados se omiten): `ruff` (probado con el binario real), `bandit`, `radon`, `vulture`
(estos tres probados solo con muestras del formato documentado, no con la herramienta real).

| Herramienta | Detecta | Estado |
|---|---|---|
| ruff | errores, imports sin usar, estilo | implementado |
| bandit | `eval`, contraseñas fijas, inyección | implementado |
| radon | complejidad ciclomática | implementado |
| vulture | código muerto | implementado |
| mypy | tipos | pendiente: ejecutarlo **ignorando la configuración del repo** (un `mypy.ini` puede cargar plugins y ejecutar código) |
| semgrep | patrones de seguridad con reglas | pendiente |
| pip-audit | dependencias con vulnerabilidades | pendiente: necesita red y `requirements.txt` |
| coverage / pytest-cov | cobertura real de las pruebas | pendiente |

Una guía de comparación: [Top 10 Python Code Analysis Tools (Jit)](https://www.jit.io/resources/appsec-tools/top-python-code-analysis-tools-to-improve-code-quality)
(artículo comercial; sirve para la lista, no para benchmarks).

## 3. Skills

Estándar abierto: [Agent Skills](https://agentskills.io/specification.md). Una skill es una carpeta con un `SKILL.md`
(frontmatter `name` y `description` obligatorios; `license`, `compatibility`, `metadata` opcionales; `scripts/`,
`references/`, `assets/` opcionales; carga progresiva).

- **Implementado:** las habilidades que el agente aprende se escriben como `skills/<nombre>/SKILL.md` válidos
  (el nombre se normaliza: solo `a-z`, `0-9` y guiones, y coincide con la carpeta). Se promueven tras 2 éxitos
  y se **retiran** si rinden menos del 50 % tras 5 usos.
- **Pendiente:** más tipos de habilidad (hoy solo "módulo faltante → stub"); `scripts/` con la comprobación;
  validar con la librería `skills-ref` del estándar; importar skills externas (OpenJarvis las instala desde GitHub).

## 4. Ideas de la investigación reciente

- [CODESKILL (arXiv 2605.25430)](https://arxiv.org/pdf/2605.25430): convierte trayectorias en un banco de skills con tres
  operaciones (extraer, evolucionar, mantener: añadir/fusionar/eliminar). Ganó ~11 puntos sobre no usar skills, pero con
  entrenamiento por refuerzo caro (~210 horas de GPU H100) y conjuntos de evaluación pequeños (150 casos). **Replicable
  aquí:** el formato de skill y el mantenimiento del banco. **No replicable gratis:** el entrenamiento.
- [Self-Evolving Coding Agents (survey, arXiv 2608.03392)](https://arxiv.org/html/2608.03392v2): la señal más usada es la
  verificación ejecutable (tests; 49 de 65 trabajos). Riesgos señalados: tests poco fiables y *reward hacking*, sobrecarga
  de reglas acumuladas, bibliotecas de skills obsoletas, evolución no reversible. Recomienda medir ganancia de adaptación,
  retención/olvido y transferencia a repos nuevos.
- **Implementado a partir de esto:** los arreglos del modelo solo cuentan si las pruebas pasan, no pueden tocar
  pruebas ni saltárselas, se revierten si fallan, y no inflan la recompensa de los temas.

## 5. Qué añadir después (por orden de valor)

1. **Probar con un modelo real y ajustar.** Es lo que más falta: todo el bucle de arreglos está probado con un modelo simulado.
   Ejecuta con `USE_OLLAMA=true` y revisa `--bench`.
2. **Evaluación con repos fijos** (un conjunto pequeño y estable de repos con bugs conocidos) para medir
   retención y transferencia, como pide el survey, en vez de depender de qué repos toquen.
3. **Memoria con embeddings** (p. ej. MiniLM) junto a BM25, y fusión/eliminación de recuerdos duplicados.
4. **Más lenguajes:** JavaScript/TypeScript (`eslint`, `npm test`) y Go. `lizard` mide complejidad en varios lenguajes.
5. **Aislamiento fuerte** para el modo real: `bubblewrap` o Docker sin red. En los runners de GitHub puede requerir
   permisos de espacios de nombres de usuario; **no lo he verificado**.
6. **Más capacidades gratuitas:** imágenes generativas locales (`stable-diffusion.cpp`, `diffusers` en CPU: lento),
   voz con Piper, video con ffmpeg. Todas son opcionales y dependen del hardware.
7. **Exponer la memoria por MCP** para que otras herramientas la consulten (OpenJarvis usa MCP y A2A).
8. **Panel web estático** (HTML en la rama `estado`) con el progreso, en lugar de solo `STATUS.md`.

### Cuarta ronda (run #7, ciclos 151-210)
- Pruebas fuertes: 3/27 pasan (11%); el 22% de la ronda anterior era ruido de muestra pequeña.
- Causa nueva y frecuente: `importlib.metadata.PackageNotFoundError` (ormar, fastcrud, factory_boy: cientos de pruebas
  fallan a la vez) porque el paquete propio del repo no está instalado. Arreglo: `deps.fake_metadata` crea un
  `*.dist-info/METADATA` mínimo (solo texto, no se ejecuta nada del repo) en una carpeta del PYTHONPATH.
- Pendiente de investigar: `ImportError while loading conftest`, incompatibilidades de versiones (flask/werkzeug),
  `requests` ausente, `bandit` > 60 s en repos grandes, y probar por primera vez el arreglo con modelo local real.

### Quinta ronda (runs #8-#10, ciclos 211-320)
- Pruebas fuertes: pytest 3/20 (4 timeouts), unittest 1/10; sin actividad del modelo local en el log.
- Nuevo: modo asistente (`asistente.py`, workflow `asistente.yml`). Pendiente: navegador (Playwright), voz/imágenes
  de entrada, plan→ejecutar→verificar, subagentes, memoria con embeddings.
- Escuela (`escuela.py`, `curriculo.py`): siguientes pasos: más ejercicios y niveles, ejercicios generados a partir de
  repos estudiados, medir si los ejemplos recordados mejoran la tasa de acierto (comparar con/sin recuerdos), y
  usar lo aprendido en el verificador de arreglos (`fixer.py`).

### Análisis del código de OpenJarvis (commit 6b53aac, Apache-2.0) — qué se tomó y qué no
Tomado (portado a `agente_ia/razonamiento.py` y a la app Android):
- `agents/loop_guard.py` → guarda contra bucles (idénticas, presupuesto, ping-pong; avisa antes de bloquear).
- `security/injection_scanner.py` → escaneo de texto externo (web/archivos/hechos) + datos delimitados `<<<DATOS EXTERNOS>>>`.
- `learning/routing/complexity.py` → complejidad de la consulta → pasos y tokens máximos.
- `memory/extractor.py` → hechos duraderos tras cada turno (salida del modelo = dato; filtrado, deduplicado, borrable por el usuario).
- `tools/think.py` → herramienta `pensar` (bloc de razonamiento sin efectos).
- `prompt/time_context.py` → hora local en el prompt. `sessions/compression.py` → recorte de observaciones viejas sin llamar al modelo.
- `agents/templates/*.toml` (topic-research, web-summarize, todo-from-notes) → "modos" de la app.
No tomado (no aporta aquí): puente Rust, canales (WhatsApp/Slack), demonio/planificador, minería, entrenamiento RL, evals, MCP/A2A, Docker, escritorio.
Siguiente: router aprendido por bandit entre modelos (si hay varios), habilidades SKILL.md en la app, resumen con modelo para sesiones largas.

### Análisis de NVIDIA Nemotron / NeMo (diciembre 2026)
Nemotron son **modelos** abiertos (pesos y datos en Hugging Face; licencia «NVIDIA Nemotron Open Model License», uso comercial permitido) y un repositorio de recetas
(`NVIDIA-NeMo/Nemotron`, Apache-2.0: entrenamiento, cookbooks de despliegue, datos). Lo útil para este proyecto está en `NVIDIA-NeMo/Switchyard` (Apache-2.0, núcleo en Rust,
commit 718e0ef): enrutamiento de modelos para agentes. El código es Rust, así que se tomaron **ideas**, reescritas desde cero en Python (`agente_ia/enrutador.py`):
- *Stage router* → `Enrutador`: modelo barato por defecto; sube al capaz según señales del historial de herramientas (severidad de errores, vueltas en círculo, exploración sin producir
  vs. producción limpia), combinadas con `tanh`; fallos repetidos fuerzan el nivel capaz; `hold` de unos turnos tras escalar; se exige al menos 2 datos antes de actuar por puntuación.
- *Advisor gate* → `revisar`: el modelo capaz no atiende turnos, solo da veredicto APRUEBO/REHACER (+ plan concreto) sobre la respuesta final; una sola revisión por tarea; falla en abierto.
- *Model selection* → `--verificar-modelo`: sondas para saber si un modelo sirve (JSON puro, herramienta con argumentos) antes de usarlo.
No tomado: gateway/servidor, bindings, traducción entre protocolos, router por prefill, costos/observabilidad (no aplican a un asistente personal gratis), Guardrails (licencia no declarada en la API de GitHub: revisar antes de copiar nada).
Modelos candidatos (sin probar aquí): Nemotron 3 Nano 4B (pequeño, pensado para local/edge) y Nemotron Nano 9B v2 para el nivel barato; la API gratuita de NVIDIA (build.nvidia.com) y OpenRouter los ofrecen. Aviso: hay reportes de que los Nemotron pequeños fallan con *tool calling* nativo con varias herramientas; este proyecto usa un protocolo JSON propio, así que conviene pasar `--verificar-modelo`.
Pendiente: llevar el enrutador a la versión web y Android; medir con un modelo real cuánto cupo ahorra.

### Revisión completa (24-dic-2026): errores corregidos
- **Seguridad/ajustes del panel:** la URL del modelo se validaba por prefijo de texto (`http://127.0.0.1.evil.com` pasaba y la clave viajaba sin cifrar) → ahora se compara el host analizado (`url_modelo_valida`).
- **Panel:** `str.isdigit()` acepta dígitos como «²»; después `int()` fallaba y la conexión se cortaba sin respuesta → `_num` (solo ASCII), topes en ciclos/ejercicios y respuesta 500 controlada si un manejador falla.
- **SSRF:** el bloqueo de IPs no cubría CGNAT (100.64/10) ni direcciones IPv4 mapeadas en IPv6 → ahora `not ip.is_global`. Pendiente (límite conocido): la resolución DNS se hace antes de conectar (DNS rebinding).
- **Sandbox:** la salida iba por tuberías en memoria; un programa que imprimía sin parar llenaba la RAM antes del tiempo límite → ahora va a archivos acotados por `RLIMIT_FSIZE`.
- **Config:** `sin_ejecucion` no estaba declarado (se creaba al vuelo en el panel) → campo con valor por defecto.
- **Workflow `agente.yml`:** la entrada `ciclos` se interpolaba dentro del script (inyección de comandos para quien pueda lanzar el flujo) → ahora va por variable de entorno.
- **Versión web:** la tarea actual se enviaba duplicada al modelo (estaba en el historial y se añadía otra vez) → corregido y con prueba.
- Menores: conexiones SQLite sin cerrar explícitamente (CPython las libera, pero avisa con `-X dev`); tipos sin anotar señalados por mypy.
