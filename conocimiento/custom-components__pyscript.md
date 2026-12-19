# custom-components/pyscript

- Estrellas: 1205 · Licencia: Apache-2.0 · Puntuación: 86.57
- Calidad medida (docs, tipos, tests): 76.3/100

## Qué hace y cómo está hecho
Este repositorio tiene 56 archivos Python y 1081 funciones. Patrones detectados: asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 14 vez/veces
- argumento mutable por defecto (def f(x=[])): 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 2 avisos (más frecuentes: RUF063 ×1, RUF071 ×1)
- **bandit**: 939 problemas (alta 0, media 15, baja 924); reglas: B101 ×923, B102 ×14, B110 ×1
- **radon**: 68 bloques complejos (rango C o peor); la peor: get_names_set (custom_components/pyscript/eval.py) con 62
- **vulture**: 63 elementos sin usar (variable ×63)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 62: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · anze3db/django-tui) …argparse] - [[asyncio]] / [[funciones]] [[async]] - cliente HTTP con requests - [[dataclasses]] - [logging] [estructurado] - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]]… 
- (nota · tarpas/pytest-testmon) …[asyncio] / [funciones] [async] - cliente HTTP con requests - [[dataclasses]] - [[logging]] [[estructurado]] - [[pruebas]] con [[pytest]] - [[pruebas]] con [[unittest]]  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]]… - (nota…
- (nota · strawberry-graphql/strawberry) …[pytest]) …[[asyncio]] / [[funciones]] [[async]] - cliente HTTP con requests - [[dataclasses]] - [[logging]] [[estructurado]] - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]…
