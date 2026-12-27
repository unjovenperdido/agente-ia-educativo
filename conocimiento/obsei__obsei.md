# obsei/obsei

- Estrellas: 1463 · Licencia: Apache-2.0 · Puntuación: 71.95
- Calidad medida (docs, tipos, tests): 73.7/100

## Qué hace y cómo está hecho
Este repositorio tiene 123 archivos Python y 1465 funciones. Patrones detectados: CLI con click, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con click
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 1 avisos (más frecuentes: F402 ×1)
- **bandit**: 1498 problemas (alta 0, media 24, baja 1474); reglas: B101 ×1437, B105 ×29, B608 ×17
- **radon**: 94 bloques complejos (rango C o peor); la peor: fetch (packages/obsei/src/obsei/sources/github.py) con 32
- **vulture**: 7 elementos sin usar (variable ×7)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 32: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · lucafaggianelli/plombery) …[click]] - [[asyncio]] / [[funciones]] [[async]]… - (nota · pallets/[click]) …[[click]]) …[[[CLI]]] con [[[click]]], [[asyncio]] / [[funciones]] [[async]], [[[dataclasses]]], [[[logging]]] [[[estructurado]]], [[[pruebas]]] con [[[pytest]]], [[[pruebas]]] con [[unittest]].  ## Patrones…
- (nota · seapagan/fastapi-template) …[CLI] con [click], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [click] - [asyncio] / [funciones] [async]…
- (nota · deedy5/ddgs) …[funciones]] [[async]] - [[dataclasses]] - [[logging]] [[estructurado]]… - (nota · seapagan/fastapi-template) …[[CLI]] con [[click]], [[asyncio]] / [[funciones]] [[async]], [[dataclasses]], [[logging]] [[estructurado]], [[pruebas]] con [[pytest]], [[pruebas]] con [unittest]…
