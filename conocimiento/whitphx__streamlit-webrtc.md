# whitphx/streamlit-webrtc

- Estrellas: 1713 · Licencia: MIT · Puntuación: 79.93
- Calidad medida (docs, tipos, tests): 64.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 78 archivos Python y 570 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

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
- **ruff**: 606 avisos (más frecuentes: UP045 ×265, UP006 ×117, UP007 ×89)
- **bandit**: 320 problemas (alta 0, media 4, baja 316); reglas: B101 ×300, B603 ×7, B607 ×5
- **radon**: 11 bloques complejos (rango C o peor); la peor: webrtc_streamer (streamlit_webrtc/component.py) con 35
- **vulture**: 3 elementos sin usar (variable ×3)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (1.14s)
- `pytest` → **fail** (0.56s)
- `compileall` → **ok** (0.09s)
- `unittest` → **fail** (0.49s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 35: difícil de probar y mantener.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **dependencias**: Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements).
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **sin_pruebas**: El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.

## Recuerdos relacionados (de repos anteriores)
- (nota · Kohei-Wada/taskdog) …[CLI] con [argparse], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async]…
- (nota · fastapi/asyncer) …[CLI] con [argparse], [[asyncio]] / [[funciones]] [[async]], [[dataclasses]], [[logging]] [[estructurado]], [[pruebas]] con [[pytest]], [[pruebas]] con [[unittest]].  ## Patrones y técnicas - [CLI] con [argparse] - [[asyncio]] / [[funciones]] [[async]…
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], cliente HTTP con requests, [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
