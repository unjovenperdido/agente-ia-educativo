# U-C4N/Autocad-MCP

- Estrellas: 745 · Licencia: MIT · Puntuación: 77.19
- Calidad medida (docs, tipos, tests): 58.3/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 5407 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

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
- **bandit**: 14350 problemas (alta 1, media 20, baja 14329); reglas: B101 ×14150, B603 ×51, B404 ×36
- **radon**: 717 bloques complejos (rango C o peor); la peor: cad_batch (server.py) con 154
- **vulture**: 66 elementos sin usar (variable ×66)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (3.18s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 14350 problemas (alta 1, media 20, baja 14329); reglas: B101 ×14150, B603 ×51, B404 ×36
- **complejidad**: Función con complejidad ciclomática 154: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse] - [asyncio] / [funciones] [async] - cliente HTTP con requests - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de…
- (nota · ClickHouse/clickhouse-connect) …[unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de…
- (nota · thom-heinrich/piratecontextprotocol) …[unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de…
