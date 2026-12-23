# anilabhadatta/educative.io_scraper

- Estrellas: 216 · Licencia: MIT · Puntuación: 70.04
- Calidad medida (docs, tipos, tests): 32.1/100

## Qué hace y cómo está hecho
Este repositorio tiene 53 archivos Python y 393 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, cliente HTTP con requests, logging estructurado.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- cliente HTTP con requests
- logging estructurado

## Errores comunes encontrados
- except: sin tipo (oculta errores): 16 vez/veces

## Herramientas de análisis estático
- **ruff**: 396 avisos (más frecuentes: BLE001 ×127, TRY002 ×99, I001 ×31)
- **bandit**: 40 problemas (alta 8, media 6, baja 26); reglas: B607 ×8, B602 ×7, B603 ×7
- **radon**: 33 bloques complejos (rango C o peor); la peor: getCourseCollectionsJson (src/ScraperType/CourseTopicScraper/ScraperModules/ApiUtility.py) con 48
- **vulture**: 6 elementos sin usar (import ×3, variable ×3)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.4s)
- `import_smoke+stub` → **fail** (0.44s)
- `import_smoke+stub` → **fail** (1.36s)
- `compileall` → **ok** (0.14s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 8 problema(s) de severidad alta: 40 problemas (alta 8, media 6, baja 26); reglas: B607 ×8, B602 ×7, B603 ×7
- **complejidad**: Función con complejidad ciclomática 48: difícil de probar y mantener.
- **dependencias**: Falta el módulo 'PIL'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).

## Recuerdos relacionados (de repos anteriores)
- (nota · xingag/spider_python) …[asyncio]] / [[funciones]] [[async]] - [[cliente]] [[HTTP]] con [[requests]] - [logging] [estructurado]  ## [Errores] comunes encontrados - [[except]]: [[sin]] [tipo] ([oculta]… - (nota · mezbaul-h/june) …[CLI]] con [argparse] - [[[[asyncio]…
- (nota · context-machine-lab/sleepless-agent) …[logging] [estructurado].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [cliente] [HTTP] con [requests] - dataclasses - [logging] [estructurado]  ## Errores comunes encontrados - [except]: [sin] tipo…
- (nota · violit-dev/violit) …june) …[[estructurado]]]].  ## Patrones y técnicas - [[[CLI]]] con [[argparse]] - [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]] - [[cliente]] [[HTTP]] con [[requests]] - [dataclasses] - [[[[logging]]]] [[[[estructurado]]]]  ## [Errores] comunes encontrados - [[[[except]]]]: [[[[sin]]]] [[[tipo…
