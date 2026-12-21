# pypyr/pypyr

- Estrellas: 646 · Licencia: Apache-2.0 · Puntuación: 74.6
- Calidad medida (docs, tipos, tests): 70.9/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 1688 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 16 vez/veces

## Herramientas de análisis estático
- **ruff**: 420 avisos (más frecuentes: I001 ×174, SIM117 ×84, PLR0402 ×27)
- **bandit**: 4790 problemas (alta 3, media 23, baja 4764); reglas: B101 ×4753, B307 ×12, B404 ×7
- **radon**: 90 bloques complejos (rango C o peor); la peor: test_get_formatted_iterable_nested_with_formatting_merge (tests/unit/pypyr/steps/contextmerge_test.py) con 31
- **vulture**: 66 elementos sin usar (variable ×66)

## Experimentos (prueba y error)
- `pytest` → **ok** (5.69s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 3 problema(s) de severidad alta: 4790 problemas (alta 3, media 23, baja 4764); reglas: B101 ×4753, B307 ×12, B404 ×7
- **complejidad**: Función con complejidad ciclomática 31: difícil de probar y mantener.
- **exito**: La estrategia 'pytest' pasó (fuerza 1.0).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse] - [asyncio] / [funciones] [async] - cliente HTTP con requests - dataclasses - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de…
- (nota · browser-use/browser-use) …[pruebas] con [pytest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - dataclasses - [logging] [estructurado] - [pruebas] con [pytest]  ## Errores comunes encontrados - [uso] de [eval]…
- (nota · anze3db/django-tui) …[pytest]) …[[argparse]] - [[asyncio]] / [[funciones]] [[async]] - cliente HTTP con requests - [dataclasses] - [logging] [estructurado] - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## Errores comunes encontrados - [[uso]] de [[eval]…
