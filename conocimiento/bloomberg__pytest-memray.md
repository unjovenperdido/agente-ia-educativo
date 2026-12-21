# bloomberg/pytest-memray

- Estrellas: 428 · Licencia: Apache-2.0 · Puntuación: 74.55
- Calidad medida (docs, tipos, tests): 73.0/100

## Qué hace y cómo está hecho
Este repositorio tiene 10 archivos Python y 100 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 142 problemas (alta 0, media 2, baja 140); reglas: B101 ×137, B314 ×2, B404 ×1
- **radon**: 4 bloques complejos (rango C o peor); la peor: pytest_runtest_makereport (src/pytest_memray/plugin.py) con 12
- **vulture**: 3 elementos sin usar (variable ×3)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], cliente HTTP con requests, [dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
- (nota · Binomica-Labs/SpliceCraft) …[CLI] con [argparse], [asyncio] / [funciones] [async], [dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async]…
- (nota · Kohei-Wada/taskdog) …[CLI] con [argparse], [asyncio] / [funciones] [async], [dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async]…
