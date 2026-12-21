# ryanfrigo/kalshi-ai-trading-bot

- Estrellas: 688 · Licencia: MIT · Puntuación: 79.86
- Calidad medida (docs, tipos, tests): 44.8/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 4600 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 2201 avisos (más frecuentes: UP006 ×656, I001 ×302, UP045 ×247)
- **bandit**: 6432 problemas (alta 0, media 17, baja 6415); reglas: B101 ×6314, B603 ×34, B404 ×22
- **radon**: 210 bloques complejos (rango C o peor); la peor: place_guarded_order (kalshi_toolbox/agent/toolbelt.py) con 77
- **vulture**: 24 elementos sin usar (variable ×22, import ×2)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.09s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 77: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · Binomica-Labs/SpliceCraft) …[CLI] con [argparse], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async]…
- (nota · Kohei-Wada/taskdog) …[CLI] con [argparse], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async]…
- (nota · fastapi/asyncer) …[CLI] con [argparse], [[asyncio]] / [[funciones]] [[async]], [[dataclasses]], [[logging]] [[estructurado]], [[pruebas]] con [[pytest]], [[pruebas]] con [[unittest]].  ## Patrones y técnicas - [CLI] con [argparse] - [[asyncio]] / [[funciones]] [[async]…
