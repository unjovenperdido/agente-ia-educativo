# mirumee/ariadne-codegen

- Estrellas: 409 · Licencia: BSD-3-Clause · Puntuación: 75.78
- Calidad medida (docs, tipos, tests): 62.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 1372 funciones. Patrones detectados: CLI con click, asyncio / funciones async, dataclasses, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con click
- asyncio / funciones async
- dataclasses
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 3 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 1590 problemas (alta 0, media 3, baja 1587); reglas: B101 ×1576, B603 ×6, B404 ×5
- **radon**: 49 bloques complejos (rango C o peor); la peor: test_get_package_generator_without_default_settings (tests/client_generators/package_generator/test_generator_generation.py) con 25
- **vulture**: 102 elementos sin usar (variable ×102)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.17s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 25: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · maldoinc/wireup) …[CLI] con argparse - [CLI] con [click] - [asyncio] / [funciones] [async] - [dataclasses] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] (riesgo…
- (nota · timofurrer/w1thermsensor) …[dataclasses], [pruebas] con [pytest].  ## Patrones y técnicas - [CLI] con [click] - [asyncio] / [funciones] [async] - [dataclasses] - [pruebas] con [pytest]  ## Errores comunes encontrados - [uso] de [eval]/[exec]…
- (nota · golf-mcp/golf) …[unittest].  ## Patrones y técnicas - [CLI] con argparse - [asyncio] / [funciones] [async] - [dataclasses] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec]…
