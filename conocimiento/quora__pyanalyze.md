# quora/pyanalyze

- Estrellas: 387 · Licencia: Apache-2.0 · Puntuación: 75.2
- Calidad medida (docs, tipos, tests): 59.1/100

## Qué hace y cómo está hecho
Este repositorio tiene 89 archivos Python y 4332 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 2 vez/veces
- argumento mutable por defecto (def f(x=[])): 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 544 problemas (alta 0, media 5, baja 539); reglas: B101 ×507, B110 ×19, B405 ×4
- **radon**: 149 bloques complejos (rango C o peor); la peor: can_assign (pyanalyze/signature.py) con 83
- **vulture**: 51 elementos sin usar (variable ×51)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.37s)
- `import_smoke+stub` → **fail** (0.32s)
- `compileall` → **ok** (0.47s)
- `pytest` → **fail** (0.57s)
- `unittest` → **fail** (0.22s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 83: difícil de probar y mantener.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **pruebas**: Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse] - [asyncio] / [funciones] [async] - cliente HTTP con requests - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de…
- (nota · david-lev/pywa) …[unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de…
- (nota · ClickHouse/clickhouse-connect) …[unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de…
