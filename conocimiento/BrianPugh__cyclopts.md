# BrianPugh/cyclopts

- Estrellas: 1321 · Licencia: Apache-2.0 · Puntuación: 79.35
- Calidad medida (docs, tipos, tests): 63.3/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 5834 funciones. Patrones detectados: asyncio / funciones async, dataclasses, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- asyncio / funciones async
- dataclasses
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 4 vez/veces
- uso de eval/exec (riesgo de seguridad): 4 vez/veces

## Herramientas de análisis estático
- **ruff**: 1 avisos (más frecuentes: UP042 ×1)
- **bandit**: 4800 problemas (alta 0, media 89, baja 4711); reglas: B101 ×4648, B604 ×73, B603 ×26
- **radon**: 178 bloques complejos (rango C o peor); la peor: generate_markdown_docs (cyclopts/docs/markdown.py) con 97
- **vulture**: 431 elementos sin usar (variable ×413, import ×18)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.18s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 97: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · holoviz/param) …[unittest]]].  ## Patrones y técnicas - [[[asyncio]]] / [[[funciones]]] [[[async]]] - [dataclasses] - [logging] [estructurado] - [[[pruebas]]] con [[[pytest]]] - [[[pruebas]]] con [[[unittest]]]  ## Errores comunes encontrados - [[[argumento]]] [[[mutable]]] por [[[defecto]]] ([[[def]…
- (nota · gidgethub/gidgethub) …[unittest]].  ## Patrones y técnicas - [[asyncio]] / [[funciones]] [[async]] - [dataclasses] - logging estructurado - [[pruebas]] con [[pytest]] - [[pruebas]] con [[unittest]]  ## Errores comunes encontrados - [[argumento]] [[mutable]] por [[defecto]] ([[def]…
- (nota · smarie/python-pytest-cases) …[asyncio]]] / [[[funciones]]] [[[async]]] - [dataclasses] - [logging] [estructurado] - [[[pruebas]]] con [[[pytest]]] - [[[pruebas]]] con [[unittest]]  ## Errores comunes encontrados - [[[argumento]]] [[[mutable]]] por [[[defecto]]] ([[def]]… - (nota · absadiki/subsai) …[[[pruebas]]… 
