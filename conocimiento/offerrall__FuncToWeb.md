# offerrall/FuncToWeb

- Estrellas: 429 · Licencia: MIT · Puntuación: 75.93
- Calidad medida (docs, tipos, tests): 53.6/100

## Qué hace y cómo está hecho
Este repositorio tiene 175 archivos Python y 2050 funciones. Patrones detectados: asyncio / funciones async, dataclasses, pruebas con pytest.

## Patrones y técnicas
- asyncio / funciones async
- dataclasses
- pruebas con pytest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 114 avisos (más frecuentes: I001 ×74, BLE001 ×7, PLW1510 ×5)
- **bandit**: 2033 problemas (alta 0, media 9, baja 2024); reglas: B101 ×2003, B603 ×6, B404 ×5
- **radon**: 24 bloques complejos (rango C o peor); la peor: _compile (src/func_to_web/models/return_parser.py) con 29
- **vulture**: 12 elementos sin usar (variable ×12)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 29: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · Andarius/piou) …y técnicas - [asyncio] / [funciones] [async] - [dataclasses] - [pruebas] con [pytest] - [pruebas] con unittest  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 1 vez…
- (nota · artbyjazi/autoclip) …[pytest].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - [dataclasses] - logging estructurado - [pruebas] con [pytest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 1…
- (nota · ManiMozaffar/aioclock) …[pytest].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - [dataclasses] - logging estructurado - [pruebas] con [pytest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 1…
