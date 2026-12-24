# django-commons/django-typer

- Estrellas: 279 · Licencia: MIT · Puntuación: 65.61
- Calidad medida (docs, tipos, tests): 47.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 755 funciones. Patrones detectados: asyncio / funciones async, dataclasses, pruebas con pytest.

## Patrones y técnicas
- asyncio / funciones async
- dataclasses
- pruebas con pytest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 7 vez/veces
- uso de eval/exec (riesgo de seguridad): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 528 problemas (alta 0, media 14, baja 514); reglas: B101 ×472, B604 ×13, B603 ×11
- **radon**: 41 bloques complejos (rango C o peor); la peor: test_parse_iso_duration (tests/test_utils.py) con 47
- **vulture**: 33 elementos sin usar (variable ×32, import ×1)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 47: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · BrianPugh/cyclopts) …[asyncio] / [funciones] [async] - [dataclasses] - [pruebas] con [pytest] - [pruebas] con unittest  ## Errores comunes encontrados - [argumento] [mutable] por [defecto] ([def] f(x=[])): 4 vez/veces - [uso]…
- (nota · holoviz/param) …y técnicas - [[[asyncio]]] / [[[funciones]]] [[[async]]] - [dataclasses] - [logging] [estructurado] - [[[pruebas]]] con [[[pytest]]] - [[[pruebas]]] con [[unittest]]  ## Errores comunes encontrados - [[[argumento]]] [[[mutable]]] por [[[defecto]]] ([[[def]]… - (nota · benavlabs…
- (nota · smarie/python-pytest-cases) …[asyncio] / [funciones] [async] - logging estructurado - [pruebas] con [pytest]  ## Errores comunes encontrados - [argumento] [mutable] por [defecto] ([def] f(x=[])): 1 vez/veces - [uso] de [eval]…
