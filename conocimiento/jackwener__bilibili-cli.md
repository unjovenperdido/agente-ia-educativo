# jackwener/bilibili-cli

- Estrellas: 1222 · Licencia: Apache-2.0 · Puntuación: 71.2
- Calidad medida (docs, tipos, tests): 59.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 24 archivos Python y 375 funciones. Patrones detectados: CLI con click, asyncio / funciones async, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con click
- asyncio / funciones async
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 353 problemas (alta 0, media 2, baja 351); reglas: B101 ×348, B404 ×2, B108 ×2
- **radon**: 18 bloques complejos (rango C o peor); la peor: video (bili_cli/commands/video.py) con 32
- **vulture**: 2 elementos sin usar (variable ×2)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.12s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 32: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · obsei/obsei) …[CLI] con [click], [asyncio] / [funciones] [async], dataclasses, [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [click] - [asyncio] / [funciones] [async]…
- (nota · lucafaggianelli/plombery) …[click]] - [[asyncio]] / [[funciones]] [[async]]… - (nota · pallets/[click]) …[[click]]) …[[[CLI]]] con [[[click]]], [[asyncio]] / [[funciones]] [[async]], [[dataclasses]], [[[logging]]] [[[estructurado]]], [[[pruebas]]] con [[[pytest]]], [[[pruebas]]] con [[unittest]].  ## Patrones…
- (nota · seapagan/fastapi-template) …[CLI] con [click], [asyncio] / [funciones] [async], dataclasses, [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [click] - [asyncio] / [funciones] [async]…
