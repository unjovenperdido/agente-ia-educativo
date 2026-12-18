# koldakov/futuramaapi

- Estrellas: 416 · Licencia: Apache-2.0 · Puntuación: 64.98
- Calidad medida (docs, tipos, tests): 70.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 187 archivos Python y 403 funciones. Patrones detectados: asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 34 problemas (alta 0, media 0, baja 34); reglas: B101 ×26, B311 ×5, B105 ×3
- **radon**: 0 bloques complejos (rango C o peor)
- **vulture**: 13 elementos sin usar (variable ×12, import ×1)

## Experimentos (prueba y error)
- `pytest` → **fail** (0.23s)
- `pytest+stub` → **fail** (0.23s)
- `import_smoke` → **fail** (0.03s)
- `import_smoke+stub` → **fail** (0.03s)
- `compileall` → **ok** (0.1s)
- `unittest` → **fail** (0.05s)

## Qué aprendí
- **correccion**: Se creó un stub para 'faker' y se reintentó: resultado fail.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **correccion**: Se creó un stub para 'fastapi' y se reintentó: resultado fail.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **pruebas**: Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest-asyncio) …[asyncio]]] / [[[funciones]]] [[[async]]] - [dataclasses] - [[pruebas]] con [[pytest]] - [[pruebas]] con [[unittest]]  ## Errores… - (nota · agronholm/apscheduler) …[[asyncio]] / [[funciones]] [[async]], [logging] [estructurado], [[pruebas]] con [[pytest]], [[pruebas]] con…
- (nota · agronholm/apscheduler) …[logging]]]] [[[[estructurado]]]], [[[[pruebas]]]] con [[[pytest]]], [[[[pruebas]]]] con [[unittest]]… - (nota · nazdridoy/kokoro-tts) …[CLI] con [argparse], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], [[dataclasses]], [[[logging]]] [[[estructurado]]], [[[pruebas]]] con [[[pytest]]… 
- (nota · nazdridoy/kokoro-tts) …[funciones]] [[async]] - [dataclasses] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores… - (nota · tirth8205/code-review-graph) …CLI con argparse, [[asyncio]] / [[funciones]] [[async]], [dataclasses], [logging] [estructurado]…
