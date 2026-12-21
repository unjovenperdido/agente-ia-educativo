# Andarius/piou

- Estrellas: 316 · Licencia: MIT · Puntuación: 77.5
- Calidad medida (docs, tipos, tests): 72.0/100

## Qué hace y cómo está hecho
Este repositorio tiene 39 archivos Python y 696 funciones. Patrones detectados: asyncio / funciones async, dataclasses, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- asyncio / funciones async
- dataclasses
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 399 problemas (alta 0, media 4, baja 395); reglas: B101 ×389, B311 ×4, B108 ×3
- **radon**: 23 bloques complejos (rango C o peor); la peor: validate_value (piou/utils.py) con 42
- **vulture**: 22 elementos sin usar (variable ×22)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.11s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 42: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · ManiMozaffar/aioclock) …y técnicas - [[asyncio]] / [[funciones]] [[async]] - [[dataclasses]] - [logging] [estructurado] - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]] ([[riesgo]] de [seguridad]… 
- (nota · fastapi/sqlmodel) …técnicas - [asyncio] / [funciones] [async] - [dataclasses] - logging estructurado - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 1…
- (nota · anze3db/django-tui) …[pytest].  ## Patrones y técnicas - CLI con argparse - [asyncio] / [funciones] [async] - [dataclasses] - [pruebas] con [pytest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]…
