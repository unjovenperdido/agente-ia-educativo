# Auriti-Labs/geo-optimizer-skill

- Estrellas: 1547 · Licencia: MIT · Puntuación: 87.19
- Calidad medida (docs, tipos, tests): 58.9/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 3281 funciones. Patrones detectados: CLI con argparse, CLI con click, asyncio / funciones async, cliente HTTP con requests, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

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
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 182 avisos (más frecuentes: E702 ×99, E701 ×48, E741 ×11)
- **bandit**: 5343 problemas (alta 0, media 26, baja 5317); reglas: B101 ×5282, B108 ×12, B110 ×10
- **radon**: 190 bloques complejos (rango C o peor); la peor: format_audit_text (src/geo_optimizer/cli/formatters.py) con 135
- **vulture**: 8 elementos sin usar (variable ×8)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 135: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[argparse]]] - [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]… - (nota · D4Vinci/Scrapling) …[[[CLI]]] con [[[argparse]]], [[[CLI]]] con [[click]], [[[asyncio]]] / [[[funciones]]] [[[async]]], [[cliente]] [[HTTP]] con [[requests]], [[[dataclasses]]], [[[logging]]] [[[estructurado]]], [[pruebas…
- (nota · peternaame-boop/ytm-player) …pytest) …[[asyncio]]]]] / [[[[[funciones]]]]] [[[[[async]]]]… - (nota · D4Vinci/Scrapling) …[[[[CLI]]]] con [[[argparse]]], [[[[CLI]]]] con [[[click]]], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], [[[cliente]]] [[[HTTP]]] con [[[requests]]], [[[[dataclasses]]]], [[[[logging]]]] [[[[estructurado]]]], [[[pruebas…
- (nota · YichengYang-Ethan/oracle3-prediction-market-agent) …[CLI] con [argparse], [CLI] con [click], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], pruebas con pytest, pruebas con unittest.  ## Patrones y…
