# kevinpbuckley/VibeUE

- Estrellas: 870 · Licencia: MIT · Puntuación: 70.51
- Calidad medida (docs, tipos, tests): 33.3/100

## Qué hace y cómo está hecho
Este repositorio tiene 75 archivos Python y 1545 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 4 vez/veces

## Herramientas de análisis estático
- **ruff**: 1056 avisos (más frecuentes: UP032 ×493, BLE001 ×126, UP031 ×122)
- **bandit**: 200 problemas (alta 2, media 6, baja 192); reglas: B101 ×118, B603 ×22, B110 ×19
- **radon**: 160 bloques complejos (rango C o peor); la peor: run (scripts/tests/skeletal_vertex_color_uv_regression.py) con 128
- **vulture**: 4 elementos sin usar (variable ×4)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 2 problema(s) de severidad alta: 200 problemas (alta 2, media 6, baja 192); reglas: B101 ×118, B603 ×22, B110 ×19
- **complejidad**: Función con complejidad ciclomática 128: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · Andarius/piou) …[uso]] de [[eval]]/[[exec]] ([[riesgo]] de [[seguridad]]): 1… - (nota · anze3db/django-tui) …[pytest].  ## Patrones y técnicas - [CLI] con [argparse] - [[asyncio]] / [[funciones]] [[async]] - [dataclasses] - [[pruebas]…
- (nota · anze3db/django-tui) …y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - dataclasses - [pruebas] con pytest  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 2 vez…
- (nota · Jwuthri/Tracely-ai) …[CLI] con [argparse] - [asyncio] / [funciones] [async] - dataclasses - [pruebas] con pytest - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 1…
