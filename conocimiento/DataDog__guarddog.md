# DataDog/guarddog

- Estrellas: 1289 · Licencia: Apache-2.0 · Puntuación: 80.68
- Calidad medida (docs, tipos, tests): 63.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 166 archivos Python y 887 funciones. Patrones detectados: CLI con argparse, CLI con click, asyncio / funciones async, cliente HTTP con requests, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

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
- uso de eval/exec (riesgo de seguridad): 37 vez/veces
- except: sin tipo (oculta errores): 4 vez/veces

## Herramientas de análisis estático
- **ruff**: 1186 avisos (más frecuentes: F821 ×368, UP045 ×163, UP006 ×88)
- **bandit**: 732 problemas (alta 19, media 145, baja 568); reglas: B101 ×475, B108 ×50, B113 ×42
- **radon**: 43 bloques complejos (rango C o peor); la peor: run_report (evals/recall.py) con 73
- **vulture**: 7 elementos sin usar (import ×5, variable ×2)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (1.68s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 19 problema(s) de severidad alta: 732 problemas (alta 19, media 145, baja 568); reglas: B101 ×475, B108 ×50, B113 ×42
- **complejidad**: Función con complejidad ciclomática 73: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[argparse]]] - [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]… - (nota · D4Vinci/Scrapling) …[[[CLI]]] con [[[argparse]]], [[[CLI]]] con [[click]], [[[asyncio]]] / [[[funciones]]] [[[async]]], [[cliente]] [[HTTP]] con [[requests]], [[[dataclasses]]], [[[logging]]] [[[estructurado]]], [[pruebas…
- (nota · peternaame-boop/ytm-player) …pytest) …[[asyncio]]]]] / [[[[[funciones]]]]] [[[[[async]]]]… - (nota · D4Vinci/Scrapling) …[[[[CLI]]]] con [[[argparse]]], [[[[CLI]]]] con [[[click]]], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], [[[cliente]]] [[[HTTP]]] con [[[requests]]], [[[[dataclasses]]]], [[[[logging]]]] [[[[estructurado]]]], [[[pruebas…
- (nota · juftin/browsr) …pytest) …[[asyncio]]]]] / [[[[[funciones]]]]] [[[[[async]]]]… - (nota · D4Vinci/Scrapling) …[[[[CLI]]]] con [[[argparse]]], [[[[CLI]]]] con [[[click]]], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], [[[cliente]]] [[[HTTP]]] con [[[requests]]], [[[[dataclasses]]]], [[[[logging]]]] [[[[estructurado]]]], [[[pruebas…
