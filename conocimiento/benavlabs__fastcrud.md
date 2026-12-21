# benavlabs/fastcrud

- Estrellas: 1603 · Licencia: MIT · Puntuación: 75.21
- Calidad medida (docs, tipos, tests): 60.6/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 1778 funciones. Patrones detectados: asyncio / funciones async, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- asyncio / funciones async
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 24 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 3113 problemas (alta 0, media 0, baja 3113); reglas: B101 ×3113
- **radon**: 75 bloques complejos (rango C o peor); la peor: _upsert_multi_under_policy (fastcrud/crud/fast_crud.py) con 46
- **vulture**: 50 elementos sin usar (import ×28, variable ×22)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.07s)
- `compileall` → **ok** (0.35s)
- `pytest` → **fail** (1.38s)
- `unittest` → **fail** (0.86s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 46: difícil de probar y mantener.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **pruebas**: Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).

## Recuerdos relacionados (de repos anteriores)
- (nota · gidgethub/gidgethub) …[unittest]].  ## Patrones y técnicas - [[asyncio]] / [[funciones]] [[async]] - dataclasses - [logging] [estructurado] - [[pruebas]] con [[pytest]] - [[pruebas]] con [[unittest]]  ## Errores comunes encontrados - [[argumento]] [[mutable]] por [[defecto]] ([[def]…
- (nota · absadiki/subsai) …[logging]]] [[[estructurado]]] - [[pruebas]] con [pytest] - [[pruebas]] con [[unittest]]  ## Errores comunes encontrados - [[[argumento]]] [[[mutable]]] por [[[defecto]]] ([[[def]]] f(x… - (nota · alirezamika/autoscraper) …[requests]], dataclasses, [[[logging]…
- (nota · vitalik/django-ninja) …[unittest].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - dataclasses - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [argumento] [mutable] por [defecto] ([def]…
