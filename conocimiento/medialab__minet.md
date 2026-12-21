# medialab/minet

- Estrellas: 385 · Licencia: GPL-3.0 · Puntuación: 82.41
- Calidad medida (docs, tipos, tests): 56.7/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 1072 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 6 vez/veces
- argumento mutable por defecto (def f(x=[])): 14 vez/veces

## Herramientas de análisis estático
- **ruff**: 25 avisos (más frecuentes: F401 ×24, F811 ×1)
- **bandit**: 341 problemas (alta 1, media 9, baja 331); reglas: B101 ×321, B311 ×7, B307 ×3
- **radon**: 71 bloques complejos (rango C o peor); la peor: action (minet/cli/twitter/attrition.py) con 60
- **vulture**: 16 elementos sin usar (variable ×10, import ×6)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 341 problemas (alta 1, media 9, baja 331); reglas: B101 ×321, B311 ×7, B307 ×3
- **complejidad**: Función con complejidad ciclomática 60: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · browser-use/browser-use) …[pruebas] con [pytest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest]  ## Errores comunes encontrados - [uso] de [eval]…
- (nota · anze3db/django-tui) …[uso]]]] de [[[[eval]]]]/[[[exec]]] ([[[riesgo]]… - (nota · [[pytest]]-dev/[[pytest]]) …[[[argparse]]] - [[asyncio]] / [[funciones]] [[async]] - cliente HTTP con requests - [[[dataclasses]]] - [[logging]] [[estructurado]] - [[[pruebas]]] con [[[pytest]]] - [[[pruebas]…
- (nota · pytest-dev/pytest) …[CLI] con [argparse] - [asyncio] / [funciones] [async] - cliente HTTP con requests - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con unittest  ## Errores comunes encontrados - [uso] de…
