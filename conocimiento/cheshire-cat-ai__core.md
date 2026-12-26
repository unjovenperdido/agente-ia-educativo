# cheshire-cat-ai/core

- Estrellas: 3092 · Licencia: GPL-3.0 · Puntuación: 64.23
- Calidad medida (docs, tipos, tests): 67.0/100

## Qué hace y cómo está hecho
Este repositorio tiene 124 archivos Python y 607 funciones. Patrones detectados: asyncio / funciones async, dataclasses, pruebas con pytest.

## Patrones y técnicas
- asyncio / funciones async
- dataclasses
- pruebas con pytest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 8 vez/veces

## Herramientas de análisis estático
- **ruff**: 350 avisos (más frecuentes: I001 ×107, UP006 ×69, UP035 ×41)
- **bandit**: 458 problemas (alta 0, media 4, baja 454); reglas: B101 ×444, B105 ×3, B108 ×3
- **radon**: 6 bloques complejos (rango C o peor); la peor: test_plugin_install (tests/mad_hatter/test_mad_hatter.py) con 17
- **vulture**: 26 elementos sin usar (variable ×26)

## Experimentos (prueba y error)
- `compileall` → **ok** (0.12s)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · BrianPugh/cyclopts) …[pruebas] con unittest.  ## Patrones y técnicas - [asyncio] / [funciones] [async] - [dataclasses] - [pruebas] con [pytest] - [pruebas] con unittest  ## Errores comunes encontrados - [argumento] [mutable] por [defecto] ([def]…
- (nota · django-commons/django-typer) …[funciones] [async], [dataclasses], [pruebas] con [pytest].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - [dataclasses] - [pruebas] con [pytest]  ## Errores comunes encontrados - [argumento] [mutable] por [defecto] ([def]…
- (nota · gidgethub/gidgethub) …[asyncio]] / [[funciones]] [[async]] - [dataclasses] - logging estructurado - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## Errores comunes encontrados - [[argumento]] [[mutable]] por [[defecto]] ([[def]]… - (nota · absadiki/subsai) …[[pruebas]…
