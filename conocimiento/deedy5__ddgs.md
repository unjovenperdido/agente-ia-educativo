# deedy5/ddgs

- Estrellas: 3145 · Licencia: MIT · Puntuación: 70.24
- Calidad medida (docs, tipos, tests): 93.1/100

## Qué hace y cómo está hecho
Este repositorio tiene 32 archivos Python y 153 funciones. Patrones detectados: CLI con click, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest.

## Patrones y técnicas
- CLI con click
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 44 problemas (alta 0, media 2, baja 42); reglas: B101 ×34, B311 ×5, B104 ×2
- **radon**: 5 bloques complejos (rango C o peor); la peor: _search_sync (ddgs/ddgs.py) con 22
- **vulture**: 3 elementos sin usar (variable ×3)

## Experimentos (prueba y error)
- `pytest` → **fail** (16.96s)
- `import_smoke` → **ok** (0.07s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 22: difícil de probar y mantener.
- **pruebas**: Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · lucafaggianelli/plombery) …[CLI] con [click], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest].  ## Patrones y técnicas - [CLI] con [click] - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado]…
- (nota · seapagan/fastapi-template) …[CLI] con [click], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [click] - [asyncio] / [funciones] [async]…
- (nota · mbarkhau/bumpver) …[click]] - [asyncio] / [funciones] [async] - [dataclasses] - [[logging]] [[estructurado]]… - (nota · ewels/rich-[click]) …[[CLI]] con [[click]], [asyncio] / [funciones] [async], [dataclasses], [[logging]] [[estructurado]], [[pruebas]] con [[pytest]], [[pruebas]…
