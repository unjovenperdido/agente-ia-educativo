# ffroliva/gflow-cli

- Estrellas: 2573 · Licencia: MIT · Puntuación: 81.37
- Calidad medida (docs, tipos, tests): 74.6/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 4365 funciones. Patrones detectados: CLI con argparse, CLI con click, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- CLI con click
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 251 avisos (más frecuentes: E501 ×196, S603 ×17, I001 ×13)
- **bandit**: 28820 problemas (alta 8, media 108, baja 28704); reglas: B101 ×27737, B603 ×347, B404 ×198
- **radon**: 819 bloques complejos (rango C o peor); la peor: locator (tests/api/transports/test_migrated_composer.py) con 92
- **vulture**: 247 elementos sin usar (variable ×244, import ×3)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.22s)
- `import_smoke+stub` → **fail** (0.22s)
- `compileall` → **ok** (4.08s)
- `pytest` → **fail** (19.82s)
- `unittest` → **fail** (3.48s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 8 problema(s) de severidad alta: 28820 problemas (alta 8, media 108, baja 28704); reglas: B101 ×27737, B603 ×347, B404 ×198
- **complejidad**: Función con complejidad ciclomática 92: difícil de probar y mantener.
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **pruebas**: Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], cliente HTTP con requests, [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
- (nota · oss-invisible/playwright_mcp) …Scrapling) …[[CLI]] con [[argparse]], [[CLI]] con [[click]], [[[asyncio]]] / [[[funciones]]] [[[async]]], cliente HTTP con requests, [[dataclasses]], [[[logging]]] [[[estructurado]]], [[[pruebas]]] con [[pytest]], [[[pruebas]]] con [unittest]… - (nota…
- (nota · ImKKingshuk/LockKnife) …[CLI] con [argparse], [CLI] con [click], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse]…
