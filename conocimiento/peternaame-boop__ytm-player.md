# peternaame-boop/ytm-player

- Estrellas: 585 · Licencia: MIT · Puntuación: 69.03
- Calidad medida (docs, tipos, tests): 58.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 3986 funciones. Patrones detectados: CLI con click, asyncio / funciones async, cliente HTTP con requests, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con click
- asyncio / funciones async
- cliente HTTP con requests
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 4910 problemas (alta 0, media 9, baja 4901); reglas: B101 ×4784, B110 ×48, B105 ×17
- **radon**: 129 bloques complejos (rango C o peor); la peor: play_track (src/ytm_player/app/_playback.py) con 57
- **vulture**: 17 elementos sin usar (variable ×17)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 57: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[asyncio]]]] / [[[[funciones]]]] [[[[async]]]… - (nota · D4Vinci/Scrapling) …[[[CLI]]] con [[argparse]], [[[CLI]]] con [[click]], [[[asyncio]]] / [[[funciones]]] [[[async]]], [[cliente]] [[HTTP]] con [[requests]], [[[dataclasses]]], [[[logging]]] [[[estructurado]]], [[[pruebas]]… - (nota…
- (nota · aaravshah1311/Agent-2) …[asyncio]]]] / [[[[funciones]]]] [[[[async]]]… - (nota · D4Vinci/Scrapling) …[[[CLI]]] con [[argparse]], [[[CLI]]] con [[click]], [[[asyncio]]] / [[[funciones]]] [[[async]]], [[cliente]] [[HTTP]] con [[requests]], [[[dataclasses]]], [[[logging]]] [[[estructurado]]], [[[pruebas]]… - (nota…
- (nota · oss-invisible/playwright_mcp) …[asyncio]]] / [[[funciones]]] [[[async]]… - (nota · D4Vinci/Scrapling) …[[CLI]] con [argparse], [[CLI]] con [[click]], [[asyncio]] / [[funciones]] [[async]], [cliente] [HTTP] con [requests], [[dataclasses]], [[logging]] [[estructurado]], [[pruebas]] con…
