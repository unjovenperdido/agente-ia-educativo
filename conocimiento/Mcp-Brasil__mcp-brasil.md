# Mcp-Brasil/mcp-brasil

- Estrellas: 1908 · Licencia: MIT · Puntuación: 80.19
- Calidad medida (docs, tipos, tests): 72.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 2135 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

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
- **bandit**: 5617 problemas (alta 1, media 78, baja 5538); reglas: B101 ×5512, B608 ×74, B106 ×13
- **radon**: 195 bloques complejos (rango C o peor); la peor: buscar_focos (src/mcp_brasil/data/inpe/client.py) con 46
- **vulture**: 115 elementos sin usar (variable ×115)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 5617 problemas (alta 1, media 78, baja 5538); reglas: B101 ×5512, B608 ×74, B106 ×13
- **complejidad**: Función con complejidad ciclomática 46: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], cliente HTTP con requests, [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
- (nota · punitarani/fli) …[CLI] con [argparse], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async]…
- (nota · Binomica-Labs/SpliceCraft) …[CLI] con [argparse], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async]…
