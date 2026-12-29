# pydantic/pydantic-extra-types

- Estrellas: 349 · Licencia: MIT · Puntuación: 65.95
- Calidad medida (docs, tipos, tests): 71.9/100

## Qué hace y cómo está hecho
Este repositorio tiene 71 archivos Python y 611 funciones. Patrones detectados: dataclasses, pruebas con pytest.

## Patrones y técnicas
- dataclasses
- pruebas con pytest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 574 problemas (alta 0, media 2, baja 572); reglas: B101 ×566, B105 ×6, B307 ×2
- **radon**: 9 bloques complejos (rango C o peor); la peor: to_iso8601_string (pydantic_extra_types/pendulum_dt.py) con 30
- **vulture**: 3 elementos sin usar (variable ×3)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.12s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 30: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · allure-framework/allure-python) …[pytest]-dev/[pytest]) …requests - [dataclasses] - logging estructurado - [[pruebas]] con [[pytest]] - [[pruebas]] con unittest  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]] ([[riesgo]] de [[seguridad]]): 22…
- (nota · Andarius/piou) …asyncio / funciones async - [dataclasses] - [pruebas] con [pytest] - [pruebas] con unittest  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 1 vez/veces  ## Herramientas…
- (nota · artbyjazi/autoclip) …[pytest].  ## Patrones y técnicas - asyncio / funciones async - [dataclasses] - logging estructurado - [pruebas] con [pytest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 1…
