# haris-musa/excel-mcp-server

- Estrellas: 4441 · Licencia: MIT · Puntuación: 83.03
- Calidad medida (docs, tipos, tests): 74.6/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 2295 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 8 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 3125 problemas (alta 0, media 19, baja 3106); reglas: B101 ×3040, B406 ×18, B405 ×18
- **radon**: 217 bloques complejos (rango C o peor); la peor: _fraction (src/excel_mcp/calc/numberformat.py) con 37
- **vulture**: 1 elementos sin usar (variable ×1)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 37: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · gpustack/vox-box) …[pytest]], [[[[pruebas]]]] con [unittest]… - (nota · nazdridoy/kokoro-tts) …[[[[CLI]]]] con [[[[argparse]]]], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], [[[dataclasses]]], [[[[logging]]]] [[[[estructurado]]]], [[[pruebas]… - (nota · vitalik/django-ninja) …[[argumento]]]] [[[[mutable]…
- (nota · absadiki/subsai) …[dataclasses]], [[[[logging]]]] [[[[estructurado]]]], [[[[pruebas]]]] con [[pytest]], [[[[pruebas]]]] con [unittest]… - (nota · nazdridoy/kokoro-tts) …[[[CLI]]] con [[[argparse]]], [[[asyncio]]] / [[[funciones]]] [[[async]]], [[dataclasses]], [[[logging]]] [[[estructurado]]], [[[pruebas]]] con… 
- (nota · vitalik/django-ninja) …[dataclasses]]], [[[[[logging]]]]] [[[[[estructurado]]]]], [[[[[pruebas]]]]] con [[[pytest]]], [[[[[pruebas]]]]] con [[unittest]]… - (nota · nazdridoy/kokoro-tts) …[[[CLI]]] con [[[argparse]]], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], [[[dataclasses]]], [[[[logging]]]] [[[[estructurado]]]], [[[[pruebas]]]] con…
