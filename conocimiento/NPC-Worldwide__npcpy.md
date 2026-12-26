# NPC-Worldwide/npcpy

- Estrellas: 1539 · Licencia: MIT · Puntuación: 79.74
- Calidad medida (docs, tipos, tests): 60.1/100

## Qué hace y cómo está hecho
Este repositorio tiene 199 archivos Python y 2377 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, cliente HTTP con requests, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- cliente HTTP con requests
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 7 vez/veces
- archivo con error de sintaxis: 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 3222 avisos (más frecuentes: UP006 ×697, BLE001 ×466, F401 ×353)
- **bandit**: 2138 problemas (alta 11, media 85, baja 2042); reglas: B101 ×1728, B311 ×93, B110 ×80
- **radon**: 202 bloques complejos (rango C o peor); la peor: get_litellm_response (npcpy/gen/response.py) con 339
- **vulture**: 59 elementos sin usar (import ×30, variable ×29)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.12s)
- `import_smoke+stub` → **fail** (0.12s)
- `import_smoke+stub` → **fail** (0.12s)
- `compileall` → **fail** (0.52s)
- `pytest` → **fail** (0.37s)
- `pytest+stub` → **fail** (0.37s)
- `unittest` → **fail** (0.97s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 11 problema(s) de severidad alta: 2138 problemas (alta 11, media 85, baja 2042); reglas: B101 ×1728, B311 ×93, B110 ×80
- **complejidad**: Función con complejidad ciclomática 339: difícil de probar y mantener.
- **dependencias**: Falta el módulo 'jinja2'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **sintaxis**: Error de sintaxis: posible versión de Python distinta a la que espera el repo.
- **dependencias**: Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements).
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], [pruebas] con pytest, [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con…
- (nota · peternaame-boop/ytm-player) …[asyncio]]]]] / [[[[[funciones]]]]] [[[[[async]]]]… - (nota · D4Vinci/Scrapling) …[[[[CLI]]]] con [[[argparse]]], [[[[CLI]]]] con [[click]], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], [[[cliente]]] [[[HTTP]]] con [[[requests]]], [[[[dataclasses]]]], [[[[logging]]]] [[[[estructurado]]]], [[[[pruebas]]]… - (nota…
- (nota · Auriti-Labs/geo-optimizer-skill) …[CLI] con [argparse], [CLI] con click, [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], [pruebas] con pytest, [pruebas] con unittest.  ## Patrones y…
