# google-antigravity/antigravity-sdk-python

- Estrellas: 4762 · Licencia: Apache-2.0 · Puntuación: 80.78
- Calidad medida (docs, tipos, tests): 66.8/100

## Qué hace y cómo está hecho
Este repositorio tiene 106 archivos Python y 2687 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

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
- **ruff**: 435 avisos (más frecuentes: I001 ×101, LOG015 ×72, UP037 ×31)
- **bandit**: 170 problemas (alta 0, media 124, baja 46); reglas: B108 ×119, B101 ×24, B110 ×7
- **radon**: 70 bloques complejos (rango C o peor); la peor: _build_harness_config (google/antigravity/connections/local/local_connection.py) con 43
- **vulture**: 7 elementos sin usar (variable ×7)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 43: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse] - [asyncio] / [funciones] [async] - cliente HTTP con requests - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de…
- (nota · ClickHouse/clickhouse-connect) …[unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de…
- (nota · NandhaKishorM/laya) …[unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de…
