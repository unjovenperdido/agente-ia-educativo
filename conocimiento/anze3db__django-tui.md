# anze3db/django-tui

- Estrellas: 302 · Licencia: MIT · Puntuación: 66.26
- Calidad medida (docs, tipos, tests): 65.6/100

## Qué hace y cómo está hecho
Este repositorio tiene 37 archivos Python y 241 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, pruebas con pytest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- pruebas con pytest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 174 problemas (alta 0, media 3, baja 171); reglas: B101 ×148, B603 ×10, B404 ×6
- **radon**: 5 bloques complejos (rango C o peor); la peor: parse (src/django_tui/introspect.py) con 26
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 26: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · allure-framework/allure-python) …[pytest]-testmon) …técnicas - [[CLI]] con [[argparse]] - [dataclasses] - logging estructurado - [[pruebas]] con [[pytest]] - [[pruebas]] con unittest  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]] ([[riesgo]] de…
- (nota · tarpas/pytest-testmon) …[uso]]] de [[[eval]]]/[[[exec]]] ([[[riesgo]]… - (nota · [pytest]-dev/[pytest]) …[[argparse]] - [asyncio] / [funciones] [async] - cliente HTTP con requests - [[dataclasses]] - [logging] [estructurado] - [[pruebas]] con [[pytest]] - [[pruebas]…
- (nota · pytest-dev/pytest) …[argparse] - [asyncio] / [funciones] [async] - cliente HTTP con requests - [dataclasses] - logging estructurado - [pruebas] con [pytest] - [pruebas] con unittest  ## Errores comunes encontrados - [uso] de [eval]/[exec]…
