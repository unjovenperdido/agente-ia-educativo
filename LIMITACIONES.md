# Limitaciones, soluciones gratuitas y qué se simuló

Estado a 26-dic-2026. «Simulación» = `python3 tests/simulador.py` (código real contra un servidor de modelo falso que falla a propósito; resultados en `SIMULACIONES.md`). Una simulación NO sustituye probar con un modelo real.

| # | Limitación | Solución gratuita | Simulación | Estado |
|---|---|---|---|---|
| 1 | **Nunca se ha probado con un modelo real** | Groq / OpenRouter (modelos `:free`) / NVIDIA build.nvidia.com / Ollama local; `--verificar-modelo` | No se puede simular la calidad de un modelo. Con modelos ≤4B espera fallos de formato y herramientas mal elegidas | **Lo haces tú**: secreto `LLM_API_KEY` + variables `LLM_BASE_URL`, `LLM_MODEL` |
| 2 | Modelos pequeños rompen el formato JSON (prosa, vallas, saltos de línea, llaves sueltas) | Analizador tolerante | #1: sobrevive a las 4 variantes probadas | ✅ Hecho (`parse_accion`, `<think>` sin cerrar) |
| 3 | Cupo gratuito por minuto (429) | Reintentos con `Retry-After` y retroceso exponencial | #2: 2 × 429 y luego responde; antes devolvía «no respondió» | ✅ Hecho (`llm._post`) |
| 4 | Cupo diario agotado / servidor caído | Mensaje con el motivo (429, 401, 404, 500…) y fallo acotado (4 intentos) | #3 y #4: termina sin colgarse y dice por qué | ✅ Hecho |
| 5 | Poco cupo en total | Enrutador barato/capaz + revisor opcional | #9 (tareas sintéticas, supuesto 30 % difíciles): ~22 % de llamadas al modelo grande | ✅ Python y web (Android pendiente) |
| 6 | Bucles de herramientas | Guarda de bucles | #5: corta a las 5 llamadas | ✅ Ya existía |
| 7 | Inyección de instrucciones en web/archivos | Escáner + datos delimitados | #6: el modelo no recibe el texto malicioso | ✅ Ya existía |
| 8 | SSRF por DNS rebinding | Resolver una vez, validar y conectar a esa IP | #7: la conexión se rechaza | ✅ Hecho. Límite: con proxy corporativo no se puede fijar la IP |
| 9 | Contexto limitado | Compresión sin llamar al modelo | #8: 242 k → 36 k caracteres en 40 pasos | ✅ Ya existía |
| 10 | Sin aislamiento, el código ajeno corre con tus permisos | Aislamiento verificado en cada equipo (Landlock del kernel >= 5.13 o bubblewrap) y sin red ni sockets por defecto; si ninguno pasa la autoprueba, NO se ejecuta código | Probado aquí con servidores falsos y archivos «canario» (pruebas `TestAislamiento`) | ⚠️ Parcial: no es una VM; para código hostil usa además una máquina virtual. `--con-red` permite red (opcional) |
| 11 | Android se firma con clave temporal (no se actualiza encima) | `bash android/crear_clave_firma.sh` + 3 secretos | Script probado con una clave de prueba | **Lo haces tú** (la clave no debe pasar por mí) |
| 12 | Web: no lee páginas ni busca en DuckDuckGo (CORS) | Wikipedia + documentos locales. Un «proxy CORS» gratuito de terceros vería tus consultas: no se usa | — | ⚠️ Sin solución segura gratuita; usa la app de Linux |
| 13 | `.deb` exige Python ≥ 3.11 (Mint 21 trae 3.10) | Instalar Python 3.11+ o actualizar a Mint 22 | El código parsea como 3.10 y `tomllib` tiene respaldo, pero no puedo ejecutarlo en 3.10 | ⚠️ No relajado: no lo puedo probar |
| 14 | Modelo local en la nube es lento (1 h 12 min por 110 ciclos en CPU) | Usar una API gratuita en vez de Ollama en Actions | — | Decisión tuya |
| 15 | Android sin enrutador, revisor ni documentos | Portar (Java) | — | Pendiente |
| 16 | Sin streaming ni voz | Streaming SSE; voz con Whisper local (ya soportado como entrada de audio) | — | Pendiente |
