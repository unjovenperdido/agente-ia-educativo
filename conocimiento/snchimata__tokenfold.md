# snchimata/tokenfold

- Estrellas: 918 · Licencia: Apache-2.0 · Puntuación: 70.05
- Calidad medida (docs, tipos, tests): 48.6/100

## Qué hace y cómo está hecho
Este repositorio tiene 154 archivos Python y 1556 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 5 vez/veces
- archivo con error de sintaxis: 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 470 avisos (más frecuentes: I001 ×148, C408 ×77, B023 ×49)
- **bandit**: 1142 problemas (alta 2, media 18, baja 1122); reglas: B101 ×939, B603 ×107, B404 ×53
- **radon**: 138 bloques complejos (rango C o peor); la peor: _build_report (eval/contextdoctor.py) con 227
- **vulture**: 16 elementos sin usar (variable ×12, import ×4)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 2 problema(s) de severidad alta: 1142 problemas (alta 2, media 18, baja 1122); reglas: B101 ×939, B603 ×107, B404 ×53
- **complejidad**: Función con complejidad ciclomática 227: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse] - [asyncio] / [funciones] [async] - cliente HTTP con requests - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de…
- (nota · ClickHouse/clickhouse-connect) …[unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de…
- (nota · thom-heinrich/piratecontextprotocol) …[unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de…
