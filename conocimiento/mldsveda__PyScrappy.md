# mldsveda/PyScrappy

- Estrellas: 268 · Licencia: MIT · Puntuación: 77.89
- Calidad medida (docs, tipos, tests): 59.2/100

## Qué hace y cómo está hecho
Este repositorio tiene 103 archivos Python y 1185 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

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
- **ruff**: 1 avisos (más frecuentes: I001 ×1)
- **bandit**: 1208 problemas (alta 0, media 8, baja 1200); reglas: B101 ×1185, B311 ×5, B108 ×5
- **radon**: 32 bloques complejos (rango C o peor); la peor: _extract_jsonld (src/pyscrappy/scrapers/ubereats.py) con 25
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.02s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 25: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · Binomica-Labs/SpliceCraft) …[CLI] con [argparse], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async]…
- (nota · Kohei-Wada/taskdog) …[CLI] con [argparse], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async]…
- (nota · fastapi/asyncer) …[CLI] con [argparse], [[asyncio]] / [[funciones]] [[async]], [[dataclasses]], [[logging]] [[estructurado]], [[pruebas]] con [[pytest]], [[pruebas]] con [[unittest]].  ## Patrones y técnicas - [CLI] con [argparse] - [[asyncio]] / [[funciones]] [[async]…
