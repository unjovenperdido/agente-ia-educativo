# punitarani/fli

- Estrellas: 3703 · Licencia: MIT · Puntuación: 87.99
- Calidad medida (docs, tipos, tests): 61.6/100

## Qué hace y cómo está hecho
Este repositorio tiene 140 archivos Python y 1906 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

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
- **ruff**: 0 avisos
- **bandit**: 2373 problemas (alta 0, media 2, baja 2371); reglas: B101 ×2346, B105 ×10, B311 ×10
- **radon**: 44 bloques complejos (rango C o peor); la peor: _search_flights_core (fli/cli/commands/flights.py) con 38
- **vulture**: 115 elementos sin usar (variable ×115)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.07s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 38: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · Binomica-Labs/SpliceCraft) …[CLI] con [argparse], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async]…
- (nota · Kohei-Wada/taskdog) …[CLI] con [argparse], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async]…
- (nota · mldsveda/PyScrappy) …[CLI] con [argparse], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async]…
