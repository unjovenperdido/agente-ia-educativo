# NSPC911/rovr

- Estrellas: 424 · Licencia: MIT · Puntuación: 68.39
- Calidad medida (docs, tipos, tests): 75.6/100

## Qué hace y cómo está hecho
Este repositorio tiene 135 archivos Python y 1409 funciones. Patrones detectados: CLI con argparse, CLI con click, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- CLI con click
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 715 problemas (alta 6, media 16, baja 693); reglas: B101 ×613, B404 ×21, B105 ×21
- **radon**: 108 bloques complejos (rango C o peor); la peor: conn (src/rovr/functions/ipc_receiver.py) con 125
- **vulture**: 5 elementos sin usar (variable ×5)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 6 problema(s) de severidad alta: 715 problemas (alta 6, media 16, baja 693); reglas: B101 ×613, B404 ×21, B105 ×21
- **complejidad**: Función con complejidad ciclomática 125: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], cliente HTTP con requests, [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
- (nota · oss-invisible/playwright_mcp) …Scrapling) …[[CLI]] con [[argparse]], [[CLI]] con [[click]], [[[asyncio]]] / [[[funciones]]] [[[async]]], cliente HTTP con requests, [[dataclasses]], [[[logging]]] [[[estructurado]]], [[[pruebas]]] con [[pytest]], [[[pruebas]]] con [unittest]… - (nota…
- (nota · whyisdifficult/jiratui) …Scrapling) …[[[CLI]]] con [[argparse]], [[[CLI]]] con [[[click]]], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], cliente HTTP con requests, [[[dataclasses]]], [[[[logging]]]] [[[[estructurado]]]], [[[[pruebas]]]] con [[[pytest]]], [[[[pruebas]]]] con [[unittest]]… - (nota…
