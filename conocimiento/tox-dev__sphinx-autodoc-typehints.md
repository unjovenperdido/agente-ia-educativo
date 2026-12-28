# tox-dev/sphinx-autodoc-typehints

- Estrellas: 589 · Licencia: MIT · Puntuación: 68.77
- Calidad medida (docs, tipos, tests): 75.0/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 1277 funciones. Patrones detectados: asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 6 vez/veces

## Herramientas de análisis estático
- **ruff**: 8 avisos (más frecuentes: RUF202 ×8)
- **bandit**: 637 problemas (alta 0, media 14, baja 623); reglas: B101 ×614, B102 ×8, B307 ×4
- **radon**: 57 bloques complejos (rango C o peor); la peor: type_combined_field_entry (src/sphinx_autodoc_typehints/_docstring/formats/napoleon/combined.py) con 25
- **vulture**: 52 elementos sin usar (variable ×49, import ×3)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 25: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · fastapi/sqlmodel) …[unittest].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] (riesgo…
- (nota · artbyjazi/autoclip) …encontrados - [[uso]] de [[eval]]/[[exec]] ([riesgo]… - (nota · fastapi/sqlmodel) …y técnicas - [[asyncio]] / [[funciones]] [[async]] - [[dataclasses]] - [[logging]] [[estructurado]] - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## Errores…
- (nota · custom-components/pyscript) …[unittest].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] (riesgo…
