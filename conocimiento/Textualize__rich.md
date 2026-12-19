# Textualize/rich

- Estrellas: 58097 · Licencia: MIT · Puntuación: 98.01
- Calidad medida (docs, tipos, tests): 70.7/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 1824 funciones. Patrones detectados: CLI con argparse, CLI con click, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- CLI con click
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- except: sin tipo (oculta errores): 6 vez/veces
- uso de eval/exec (riesgo de seguridad): 4 vez/veces

## Herramientas de análisis estático
- **ruff**: 404 avisos (más frecuentes: UP037 ×54, I001 ×52, UP035 ×51)
- **bandit**: 1432 problemas (alta 2, media 8, baja 1422); reglas: B101 ×1402, B311 ×10, B310 ×3
- **radon**: 64 bloques complejos (rango C o peor); la peor: _render (rich/table.py) con 49
- **vulture**: 13 elementos sin usar (variable ×13)

## Experimentos (prueba y error)
- `pytest` → **ok** (5.98s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 2 problema(s) de severidad alta: 1432 problemas (alta 2, media 8, baja 1422); reglas: B101 ×1402, B311 ×10, B310 ×3
- **complejidad**: Función con complejidad ciclomática 49: difícil de probar y mantener.
- **exito**: La estrategia 'pytest' pasó (fuerza 1.0).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], cliente HTTP con requests, [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
- (nota · oss-invisible/playwright_mcp) …Scrapling) …[[CLI]] con [[argparse]], [[CLI]] con [[click]], [[[asyncio]]] / [[[funciones]]] [[[async]]], cliente HTTP con requests, [[dataclasses]], [[[logging]]] [[[estructurado]]], [[[pruebas]]] con [[pytest]], [[[pruebas]]] con [unittest]… - (nota…
- (nota · whyisdifficult/jiratui) …Scrapling) …[[[CLI]]] con [[argparse]], [[[CLI]]] con [[[click]]], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], cliente HTTP con requests, [[[dataclasses]]], [[[[logging]]]] [[[[estructurado]]]], [[[[pruebas]]]] con [[[pytest]]], [[[[pruebas]]]] con [[unittest]]… - (nota…
