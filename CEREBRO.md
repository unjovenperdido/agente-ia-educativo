# ¿Cómo «piensa» esta IA sin APIs? (y cómo conseguirlo en tu computadora)

## 1. La base de cualquier IA conversacional
Lo que llamamos «pensar» sale de un **modelo de lenguaje**: un archivo enorme de números (los *pesos*) que, dado un texto, calcula cuál
es la siguiente palabra más probable. Repetido palabra tras palabra, de ahí emergen respuestas, razonamientos y código.
Todo lo demás (herramientas, memoria, bucles) es *andamiaje* alrededor de ese cerebro. Hay solo tres maneras de tener el cerebro:

| Manera | Quién ejecuta los pesos | Costo | Calidad |
|---|---|---|---|
| **API** (Grok, Groq, OpenRouter…) | El servidor de otra empresa | Cupo gratuito limitado | Alta (modelos enormes) |
| **Local** (Ollama, llama.cpp) | **Tu computadora** | Gratis; usa tu CPU/GPU y RAM | Media-baja (modelos de 1B a 8B en equipos comunes) |
| **Sin modelo** | Nadie: reglas + búsqueda | Gratis | **No razona**; solo hace lo que está programado |

«Sin APIs y que piense» = la fila 2. No existe una cuarta fila: sin pesos no hay pensamiento, solo reglas.

## 2. Mapa de este código
- **Cerebro** (`llm.py`, `enrutador.py`): lo único que necesita un modelo. Habla con Ollama, con un servidor local compatible con OpenAI (llama.cpp, LM Studio) o con una API.
- **Cuerpo** (`asistente.py`): herramientas (buscar, leer, escribir archivos, ejecutar Python aislado, calcular…).
- **Memoria** (`db.py`, `memory.py`, `documentos.py`): SQLite con búsqueda de texto completo (BM25). **Funciona sin modelo.**
- **Control** (`razonamiento.py`): bucle ReAct, guarda anti-bucles, escáner de inyecciones, presupuesto por complejidad. **Funciona sin modelo** (decide cuándo parar, no qué decir).
- **Aprendizaje** (`topics.py`, `scoring.py`, `planner.py`, `escuela.py`, `fixer.py`): selección de repos con bandidos y análisis estático **sin modelo**; la Escuela y los arreglos automáticos **sí** necesitan modelo.
- **Modo sin modelo** (`basico.py`, nuevo): si no hay modelo, el asistente calcula (con un evaluador seguro), da la hora, anota y recita hechos, busca en tus documentos y memoria, busca en la web y lee URLs. No redacta ni razona.

## 3. Qué hacer para tener el cerebro local (Linux Mint)
1. **Mira tu equipo:** `free -h` (RAM) y `lscpu | grep "Model name"`. La RAM manda: el modelo ocupa más o menos su tamaño en disco (cuantizado a 4 bits ≈ 0,6 GB por cada mil millones de parámetros) más margen.
2. **Instala Ollama** (gratis, de ollama.com; revisa allí las instrucciones vigentes para Linux).
3. **Elige un modelo según tu RAM** (nombres a verificar en ollama.com/library; los tamaños son orientativos):
   - 4 GB: modelo de ~1B–2B. Responde, pero falla con varias herramientas.
   - 8 GB: ~4B (el flujo de la nube usa `qwen3:4b`). Es el mínimo razonable para este asistente.
   - 16 GB o GPU con 8 GB+: ~8B. Notablemente mejor.
   `ollama pull qwen3:4b`
4. **Conéctalo:** `export OLLAMA_MODEL=qwen3:4b` (o en el panel: Ajustes → Modelo Ollama).
   Con llama.cpp o LM Studio: `LLM_BASE_URL=http://127.0.0.1:8080/v1` (http solo se acepta hacia tu propia máquina).
5. **Compruébalo:** `python3 agente_ia/agent.py --verificar-modelo`. Si ambas pruebas salen `[OK]`, el modelo sigue el protocolo del asistente.
6. **Combínalo:** el modelo local como «barato» y una API gratuita como `LLM_MODEL_CAPAZ` para lo difícil (ver README, «Enrutador»).

## 4. Expectativas honestas
Un modelo local de 4B **no** piensa como los modelos grandes de los servicios en la nube: se pierde con tareas de varios pasos, inventa más y es lento en CPU (decenas de segundos por respuesta). Lo que sí logra: respuestas cortas, resumir tus documentos, usar herramientas simples, y todo **sin enviar nada fuera** de tu computadora. El resto del proyecto (guardas, memoria, enrutador, reintentos) existe precisamente para sacar lo mejor de modelos pequeños.
