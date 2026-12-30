# Doble-2/osint-d2

- Estrellas: 301 · Licencia: MIT · Puntuación: 66.67
- Calidad medida (docs, tipos, tests): 60.8/100

## Qué hace y cómo está hecho
Este repositorio tiene 136 archivos Python y 991 funciones. Patrones detectados: CLI con argparse, CLI con click, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- CLI con click
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: no disponible (salió con código 101: sage: "Resource temporarily unavailable" }
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace)
- **bandit**: 912 problemas (alta 0, media 6, baja 906); reglas: B101 ×881, B110 ×7, B311 ×5
- **radon**: 90 bloques complejos (rango C o peor); la peor: _analyze_person (src/adapters/ai_analyst.py) con 86
- **vulture**: 3 elementos sin usar (variable ×3)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 86: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · JoeanAmier/XHS-Downloader) …aiomonitor) …[[CLI]] con [argparse], [[CLI]] con [[click]], [[asyncio]] / [[funciones]] [[async]], cliente HTTP con requests, [[dataclasses]], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones…
- (nota · Auriti-Labs/geo-optimizer-skill) …[CLI] con [argparse], [CLI] con [click], [asyncio] / [funciones] [async], cliente HTTP con requests, [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y…
- (nota · oss-invisible/playwright_mcp) …Scrapling) …[[CLI]] con [[argparse]], [[CLI]] con [[click]], [[[asyncio]]] / [[[funciones]]] [[[async]]], cliente HTTP con requests, [[dataclasses]], [[[logging]]] [[[estructurado]]], [[[pruebas]]] con [[pytest]], [[[pruebas]]] con [unittest]… - (nota…
