# D4Vinci/Scrapling

- Estrellas: 109736 · Licencia: BSD-3-Clause · Puntuación: 94.79
- Calidad medida (docs, tipos, tests): 65.8/100
- Redacción del resumen: modelo (openai/gpt-oss-20b); (deducido) = el modelo lo supuso: no lo leyó en el README ni en el código

## Qué problema resuelve  
Scrapling facilita la extracción de datos de páginas web modernas, ofreciendo una API sencilla y un CLI que permite realizar peticiones HTTP, abrir navegadores con características de stealth y guardar el contenido en archivos. Se orienta a desarrolladores que necesitan recopilar información de sitios con JavaScript o estructuras complejas sin escribir código repetitivo.

## Cómo se usa  
```bash

scrapling get [enlace omitido] -o output.html

scrapling spider nombre_spider
```
El comando `scrapling` invoca la función `main` de `scrapling.cli`. El sub‑comando `get` llama a la función `get` que realiza una petición GET y escribe el contenido en el archivo especificado. (El README muestra estos ejemplos; no se incluyen más detalles aquí.)
(deducido: el ejemplo no aparece tal cual en el README)

## Cómo está organizado  
- **agent‑skill/**: 4 módulos Python que integran Scrapling con agentes de IA.  
- **docs/**: documentación completa, incluyendo secciones de AI, API, CLI y tutoriales.  
- **scrapling/**: núcleo de la librería con subpaquetes `core`, `engines`, `fetchers`, `integrations`, `spiders`.  
- **tests/**: 111 archivos de prueba que cubren los módulos principales.  
- **scripts**: `cleanup.py` y `benchmarks.py` para mantenimiento y rendimiento.  
- **CLI**: `scrapling.cli` expone los comandos `scrapling` y `scrapling-mcp`.  
- **API pública**: funciones como `extract`, `get`, `post`, `fetch`, y clases `Selector`, `Selectors` están documentadas con docstrings.

## Qué se puede aprender  
- **Diseño de CLI**: uso de `argparse` y `click` para crear interfaces de línea de comandos robustas.  
- **Web scraping avanzado**: manejo de navegadores stealth con `StealthyFetcher` y extracción de contenido con múltiples parsers (lxml, BeautifulSoup, pyquery, etc.).  
- **Estructura de paquetes Python**: organización de código en subpaquetes, pruebas con `pytest` y `unittest`, y configuración de CI/CD.  
- **Integraciones**: cómo conectar la librería con frameworks externos a través del paquete `integrations`.  
- **Buenas prácticas**: logging estructurado, uso de dataclasses, y pruebas automatizadas.

## Patrones y técnicas
- CLI con argparse
- CLI con click
- asyncio / funciones async
- cliente HTTP con requests
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 4259 problemas (alta 0, media 28, baja 4231); reglas: B101 ×4182, B105 ×22, B311 ×12
- **radon**: 151 bloques complejos (rango C o peor); la peor: test_browser_extract_live_mcp_round_trip (tests/ai/test_browser_extract.py) con 41
- **vulture**: 2 elementos sin usar (import ×1, variable ×1)

## Experimentos (prueba y error)
- `unittest` → **fail** (0.1s)
- `unittest+stub` → **fail** (0.1s)
- `pytest` → **fail** (0.2s)
- `pytest+stub` → **fail** (0.2s)
- `pytest+stub` → **fail** (0.2s)
- `import_smoke` → **fail** (0.1s)
- `import_smoke+stub` → **fail** (0.1s)
- `import_smoke+stub` → **fail** (0.1s)
- `compileall` → **ok** (0.3s)

## Qué aprendí
- **correccion**: Se creó un stub para 'typing_extensions' y se reintentó: resultado fail.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **correccion**: Se creó un stub para 'lxml' y se reintentó: resultado fail.
- **correccion**: Se creó un stub para 'lxml' y se reintentó: resultado fail.
- **dependencias**: Falta el módulo 'lxml.html'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **correccion**: Se creó un stub para 'requests' y se reintentó: resultado fail.
- **correccion**: Se creó un stub para 'autoscraper' y se reintentó: resultado fail.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
