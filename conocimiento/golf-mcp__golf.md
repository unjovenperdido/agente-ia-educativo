# golf-mcp/golf

- Estrellas: 849 · Licencia: Apache-2.0 · Puntuación: 70.54
- Calidad medida (docs, tipos, tests): 92.7/100

## Qué hace y cómo está hecho
Este repositorio tiene 69 archivos Python y 632 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 3 vez/veces
- except: sin tipo (oculta errores): 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 253 avisos (más frecuentes: ANN201 ×108, ANN001 ×61, C901 ×34)
- **bandit**: 820 problemas (alta 0, media 8, baja 812); reglas: B101 ×790, B110 ×14, B104 ×5
- **radon**: 46 bloques complejos (rango C o peor); la peor: _generate_server (src/golf/core/builder.py) con 99
- **vulture**: 4 elementos sin usar (import ×2, variable ×2)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 99: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · anze3db/django-tui) …[dataclasses], [pruebas] con [pytest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [dataclasses] - [pruebas] con [pytest]  ## Errores comunes encontrados - [uso] de [eval]/[exec]…
- (nota · Jwuthri/Tracely-ai) …[unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [dataclasses] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec]…
- (nota · python-cmd2/cmd2) …[unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [dataclasses] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec]…
