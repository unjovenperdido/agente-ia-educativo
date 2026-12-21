# sqlalchemy/alembic

- Estrellas: 4514 · Licencia: MIT · Puntuación: 82.94
- Calidad medida (docs, tipos, tests): 52.9/100

## Qué hace y cómo está hecho
Este repositorio tiene 121 archivos Python y 3550 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- except: sin tipo (oculta errores): 7 vez/veces
- uso de eval/exec (riesgo de seguridad): 8 vez/veces
- argumento mutable por defecto (def f(x=[])): 17 vez/veces

## Herramientas de análisis estático
- **ruff**: 1090 avisos (más frecuentes: UP031 ×439, I001 ×135, RUF100 ×96)
- **bandit**: 462 problemas (alta 0, media 38, baja 424); reglas: B101 ×397, B105 ×16, B108 ×15
- **radon**: 69 bloques complejos (rango C o peor); la peor: _compare_indexes_and_uniques (alembic/autogenerate/compare/constraints.py) con 55
- **vulture**: 34 elementos sin usar (variable ×33, import ×1)

## Experimentos (prueba y error)
- `pytest` → **ok** (16.33s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 55: difícil de probar y mantener.
- **exito**: La estrategia 'pytest' pasó (fuerza 1.0).

## Recuerdos relacionados (de repos anteriores)
- (nota · CloakHQ/CloakBrowser) …[unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [except]: sin…
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], cliente HTTP con requests, [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
- (nota · context-machine-lab/sleepless-agent) …[CLI]] con [[argparse]] - [[asyncio]] / [[funciones]] [[async]] - [cliente] [HTTP] con [requests] - [[dataclasses]] - [[logging]] [[estructurado]] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [[except]]: sin…
