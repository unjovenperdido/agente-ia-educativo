# Agente IA educativo

Un bucle autónomo, gratuito y experimental que busca repositorios públicos de GitHub, los estudia,
los prueba en un sandbox y documenta lo aprendido. Se ejecuta solo en GitHub Actions (gratis en
repositorios públicos) o en tu propio equipo.

## Cómo funciona en la nube

- Una vez al día, el workflow **Agente educativo** corre 20 ciclos (editable en el workflow) y guarda su estado en la rama **`estado`**
  (base de datos SQLite, notas en `conocimiento/`, diario por ciclo y `STATUS.md` con el panel).
- Dos jobs separados: `estudiar` (ejecuta código ajeno, **solo permisos de lectura**) y `guardar`
  (publica el estado, **no ejecuta código ajeno**). Así un repo malicioso no puede escribir en tu repositorio.
- Cada ejecución arranca en una máquina virtual nueva y se destruye al terminar.

## Qué hace al aprender (ideas inspiradas en OpenJarvis, todo gratis y local)

[OpenJarvis](https://scalingintelligence.stanford.edu/blogs/openjarvis) (Stanford, Apache 2.0) es un framework
de agentes locales. De él se adaptaron estas ideas, sin dependencias de pago:

| Idea | Cómo está aquí |
|---|---|
| Orquestador que reparte el trabajo | `planner.py` decide en cada ciclo: explorar, estudiar, capacidades, resumen |
| Memoria con recuperación local | `memory.py`: SQLite FTS5 + BM25. Pregunta con `--ask "..."` (`preguntar.py`: responde solo con las notas y cita el repositorio) |
| Bucle de aprendizaje | Estrategias y temas se eligen con bandidos; `epsilon` se adapta a los resultados recientes |
| Curiosidad | De los repos buenos deduce temas nuevos (`python <librería>`) |
| Eficiencia como métrica | Tiempo, sandbox, disco y peticiones por ciclo en `STATUS.md` |
| Skills aprendidas | `PLAYBOOK.md`: reglas y estrategias destiladas de su propia experiencia |
| Trazas de decisión | Tabla `traces`: qué estrategia eligió, con qué `epsilon` y qué habilidades aplicó |
| Skills que se generan solas | Un arreglo que funciona 2 veces se promueve a `skills/<nombre>/SKILL.md` y se aplica de antemano |
| `jarvis bench` | `python agente_ia/agent.py --bench`: ¿mejora con la experiencia? |
| `jarvis doctor` | `python agente_ia/agent.py --doctor` |
| Plugins de análisis | `plugins.py`: ruff, bandit, radon y vulture (opcionales; se omiten si no están) |
| Arreglos con LLM verificados | `fixer.py`: el modelo propone un parche; solo se acepta si las pruebas pasan |
| Motor de inferencia intercambiable | Ollama (`OLLAMA_MODEL`) o cualquier servidor compatible con OpenAI (`LLM_BASE_URL`) |

```bash
python3 agente_ia/agent.py --doctor                          # qué puede hacer tu equipo
python3 agente_ia/agent.py --ask "cómo se usa typing_inspect"  # responde solo con sus notas y cita el repositorio
                                                              # (si no lo sabe: "No lo he aprendido todavía")
python3 agente_ia/agent.py --real --renovar-notas 5              # reescribe 5 notas antiguas con el formato nuevo (necesita modelo)
# Desde Actions: "Agente educativo" → Run workflow → campo "pregunta" (solo responde, no estudia ni ejecuta código)
python3 agente_ia/agent.py --bench                           # informe de progreso
```

## Modelo local opcional

Sin modelo, el agente funciona con plantillas. Con uno (Ollama o un servidor compatible con OpenAI) redacta mejores
notas y **propone arreglos para las pruebas que fallan**. Un arreglo solo cuenta si las pruebas pasan después, no puede
tocar archivos de pruebas ni saltárselas, y se revierte si falla. En Actions: variable `USE_OLLAMA=true` y, si quieres,
`OLLAMA_MODEL` (defecto `qwen3:4b`). El tiempo total en llamadas al modelo se limita a 25 minutos por ejecución.
Detalles y alternativas en [ROADMAP.md](ROADMAP.md).

## Puesta en marcha (5 minutos)

1. Crea un repositorio **público** en GitHub (por ejemplo `agente-ia-educativo`) y sube este contenido.
2. Pestaña **Settings → Actions → General → Workflow permissions**: elige *Read and write permissions*.
3. Pestaña **Actions → Agente educativo → Run workflow** para lanzar la primera ejecución.
4. Mira la rama `estado`: `STATUS.md` muestra el progreso y `conocimiento/` las notas didácticas.

## Uso local

```bash
python3 agente_ia/agent.py --simulate --cycles 8 --sleep 0      # sin red, seguro
python3 -m unittest discover -s tests -v                        # pruebas del agente
python3 agente_ia/agent.py --real                               # solo análisis estático
```

`--execute-untrusted` ejecuta pruebas de repos ajenos: úsalo solo en la nube o dentro de una VM.
Para un servicio local con reinicio automático, mira `deploy/agente.service`.

## Límites conocidos

- Sin LLM, el aprendizaje es estadístico simple. Con `OLLAMA_MODEL` (local) mejoran las explicaciones.
- Imágenes con Pillow son tarjetas, no generativas. El video usa ffmpeg (el workflow lo instala); no lo pude probar de extremo a extremo.
- El estado crece con el tiempo: si la rama `estado` pesa demasiado, se puede reiniciar (el diario se conserva en Markdown).

## Modo asistente (gratis, con herramientas)
`python agente_ia/agent.py --real --tarea "investiga X y resume"` — bucle de herramientas: búsqueda web, leer URLs,
archivos (solo en su carpeta de trabajo), Python en sandbox, memoria y habilidades. Desde el móvil: Actions → **Asistente** →
Run workflow → escribe la tarea; la respuesta sale en el resumen de la ejecución.
Modelo: `USE_OLLAMA=true` (pequeño, lento, sin cuentas) o un nivel gratuito compatible con OpenAI
(`LLM_BASE_URL`, `LLM_MODEL`, secreto `LLM_API_KEY`). Límites: un modelo pequeño razona bastante menos que uno grande;
sin navegador interactivo; sin entrada de imágenes; el `ejecutar_python` NO bloquea la red (úsalo solo en la nube).

## Escuela de programación
`python agente_ia/agent.py --real --escuela 5` (o Actions → **Escuela**): el modelo escribe soluciones a ejercicios de
`curriculo.py` (4 niveles, 15 ejercicios), recibe solo el resultado de pruebas ocultas, corrige hasta 3 veces y guarda lo
aprendido (ejemplos resueltos + lecciones de errores). Un nivel se desbloquea con ≥ 80 % de aciertos en el anterior.
Progreso en `conocimiento/ESCUELA.md`. El código que escribe el modelo corre en la sandbox con límites de tiempo.
Ojo: el modelo no puede "ver" las pruebas, pero un modelo pequeño aprenderá poco; con uno mejor (API gratuita) se nota más.

> **¿Sin APIs?** Lee [CEREBRO.md](CEREBRO.md): cómo «piensa» la IA, qué funciona sin modelo y cómo correr uno local gratis.
> Limitaciones conocidas y sus soluciones gratuitas: [LIMITACIONES.md](LIMITACIONES.md). Simulaciones de fallos: [SIMULACIONES.md](SIMULACIONES.md) (`python3 tests/simulador.py`).

## Enrutador de modelos (idea de NVIDIA NeMo Switchyard)

Para gastar poco cupo gratuito: un modelo **barato** (`LLM_MODEL`) atiende casi todo y un modelo **capaz** (`LLM_MODEL_CAPAZ`, opcional) entra solo cuando el historial muestra problemas (errores seguidos, vueltas en círculo, formato JSON roto). Las tareas «complejas» empiezan directamente con el capaz. Con `LLM_REVISOR=1` el modelo capaz además revisa **una vez** la respuesta final de las tareas moderadas/complejas (APRUEBO o REHACER con un plan concreto; si el revisor falla, se aprueba). Sin `LLM_MODEL_CAPAZ` todo funciona como antes. En el panel está en Ajustes; en GitHub, como variables `LLM_MODEL_CAPAZ` y `LLM_REVISOR`.

`python3 agente_ia/agent.py --verificar-modelo` hace dos sondas (¿responde JSON puro? ¿elige herramienta con argumentos?) para saber si un modelo sirve **antes** de usarlo, igual que recomienda Switchyard.

## Versión web (para probar rápido)

`web/index.html` es una página única (sin servidor y sin dependencias; el único script de un tercero es el motor del modelo en el navegador, que solo se carga si aceptas el aviso). **Pruébala ya**: descarga `web/index.html` del repositorio y ábrela con doble clic en tu navegador, o publícala con GitHub Pages (Settings → Pages → Source: *GitHub Actions*; el workflow *Web* la despliega solo en cada cambio).

1. Abre ⚙️ Ajustes, elige un proveedor (Groq u OpenRouter tienen nivel gratuito; también sirve xAI Grok si permite CORS) y pega tu clave. La clave se queda **solo en tu navegador** y solo se envía al proveedor elegido.
2. Escribe una tarea. Herramientas en el navegador: pensar, calculadora segura (sin `eval`), Wikipedia, búsqueda en tus documentos (📚), memoria de hechos (🧠, visible y borrable) e imágenes (📷, si el modelo es multimodal).
3. Trae las ideas de OpenJarvis: guarda anti-bucles, escáner de inyección, presupuesto por complejidad.

**Multiherramienta (en construcción).** Pestañas **Chat** y **Utilidades**:
- **Chat con dos motores:** la nube (tu clave, guardada solo en tu navegador) o un **modelo dentro del navegador** con WebLLM (hoy: Qwen2.5 0.5B, ≈ 290 MB). Antes de descargar, la página muestra el tamaño y los servidores que contactará (jsDelivr y Hugging Face) y pide tu aceptación; sin WebGPU lo dice y todo lo demás sigue funcionando. El modelo local solo conversa (sin herramientas del agente); el motor no se guarda como preferencia, así que nunca se descarga nada sin que lo pidas en esa visita.
- **Utilidades sin IA ni red:** por ahora, JSON (validar y dar formato). Pendientes: resumir, traducir y preguntar a un documento con el modelo local.
- Pruebas: `node web/prueba_nucleo.js` (lógica) y `python3 web/prueba_interfaz.py` (interfaz con Chrome sin pantalla; no usa Internet).

Límites: el navegador no puede leer páginas web arbitrarias ni buscar en DuckDuckGo (CORS), ni ejecutar código; para eso usa la app de Linux. Si ves «No se pudo conectar», el proveedor no permite llamadas desde el navegador o la URL/clave es incorrecta. Tras editar `web/nucleo.js` o `web/plantilla.html`, ejecuta `python3 web/construir.py`.

## App descargable (Linux)
**Pestañas del panel:** Chat (conversaciones guardadas, ver cómo razonó, exportar a Markdown, adjuntar imagen/audio/video con 📎) ·
Documentos (tu base de conocimiento: texto, markdown, código, csv, json y PDF; el asistente la consulta) · Memoria (hechos que
recuerda de ti; los ves y borras) · Escuela (ejercicios de programación) · Aprendizaje (el agente que estudia repos de GitHub,
solo con bubblewrap) · Ajustes (modelo, audio, token de GitHub).
**Ver, oír y analizar:** imágenes con un modelo de visión (API compatible u Ollama: `gemma4:e4b`, `qwen3-vl`, `moondream`);
audio con whisper.cpp (`WHISPER_MODEL`), `faster-whisper` o una API `/audio/transcriptions` (`STT_MODEL`); video = fotogramas
(ffmpeg) + audio. Dependencias opcionales: `sudo apt install ffmpeg poppler-utils bubblewrap`.

Descarga de **Releases**: `agente-ia_<versión>_all.deb` (o `agente-ia.pyz`, un solo archivo) y `SHA256SUMS`.
```
sha256sum -c SHA256SUMS --ignore-missing      # comprueba que la descarga no está alterada
sudo apt install ./agente-ia_0.1.0_all.deb     # Linux Mint / Ubuntu / Debian (Python ≥ 3.11)
agente-ia                                      # o búscalo como "Agente IA" en el menú
```
Abre un panel en tu navegador **solo accesible desde tu equipo** (127.0.0.1, con token aleatorio por arranque).
Sin telemetría. Tus datos y ajustes quedan en `~/.local/share/agente-ia` y `~/.config/agente-ia/ajustes.json` (0600).
Seguridad honesta: el código del modelo solo se ejecuta si el equipo ofrece un aislamiento que el propio programa
comprueba (Landlock del kernel Linux ≥ 5.13, o bubblewrap); si no, la ejecución queda desactivada. Con aislamiento solo
ve las carpetas del sistema y su carpeta de trabajo, pero no es un aislamiento perfecto. El .deb no está firmado: verifica la suma SHA256 contra la página del release.
Para generarlo tú mismo: `python3 packaging/build.py 0.1.0`.

## App Android
APK en **Releases** (`android-v0.1.0`): `agente-ia-<versión>.apk`, `SHA256SUMS` y `certificado.txt`. Instalación: abre el APK en el
teléfono y permite "instalar de esta fuente" cuando Android lo pida (es una app fuera de Play Store). En Ajustes pon la URL
HTTPS de tu API compatible con OpenAI (p. ej. Grok/Groq/OpenRouter), el modelo y la clave.
Es un cliente ligero: chat + búsqueda web + leer páginas + imagen adjunta (si el modelo admite visión). No ejecuta el agente
Python ni la escuela (eso corre en el PC o en GitHub Actions). Seguridad: solo permiso INTERNET, solo HTTPS, sin copias de
seguridad, clave cifrada con Android Keystore, sin telemetría ni dependencias externas, herramientas bloquean redes internas.
Firma: sin tus propios secretos (`ANDROID_KEYSTORE_B64`, `ANDROID_KEYSTORE_PASS`, `ANDROID_KEY_ALIAS`) cada versión se firma con
una clave temporal y para actualizar hay que desinstalar la anterior.
