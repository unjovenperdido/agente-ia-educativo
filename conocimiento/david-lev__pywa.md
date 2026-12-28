# david-lev/pywa

- Estrellas: 608 · Licencia: MIT · Puntuación: 75.96
- Calidad medida (docs, tipos, tests): 70.7/100

## Qué hace y cómo está hecho
Este repositorio tiene 161 archivos Python y 3171 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 1284 problemas (alta 0, media 13, baja 1271); reglas: B101 ×1130, B106 ×98, B105 ×36
- **radon**: 64 bloques complejos (rango C o peor); la peor: test_comp_and_params_to_dict (tests/test_templates.py) con 50
- **vulture**: 20 elementos sin usar (variable ×20)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.47s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 50: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse] - [asyncio] / [funciones] [async] - cliente HTTP con requests - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de…
- (nota · ClickHouse/clickhouse-connect) …[unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de…
- (nota · thom-heinrich/piratecontextprotocol) …[unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de…
