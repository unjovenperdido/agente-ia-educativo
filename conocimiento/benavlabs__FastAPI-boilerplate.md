# benavlabs/FastAPI-boilerplate

- Estrellas: 2128 · Licencia: MIT · Puntuación: 79.36
- Calidad medida (docs, tipos, tests): 71.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 1811 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 2716 problemas (alta 2, media 3, baja 2711); reglas: B101 ×2506, B105 ×98, B106 ×60
- **radon**: 19 bloques complejos (rango C o peor); la peor: create_application (backend/src/infrastructure/app_factory.py) con 67
- **vulture**: 94 elementos sin usar (variable ×91, import ×3)

## Experimentos (prueba y error)
- `compileall` → **ok** (0.41s)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 2 problema(s) de severidad alta: 2716 problemas (alta 2, media 3, baja 2711); reglas: B101 ×2506, B105 ×98, B106 ×60
- **complejidad**: Función con complejidad ciclomática 67: difícil de probar y mantener.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], cliente HTTP con requests, [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
- (nota · alesaccoia/VoiceStreamAI) …[CLI]] con [[argparse]], [[asyncio]] / [[funciones]] [[async]], [dataclasses], [[logging]] [[estructurado]], [[pruebas]] con [pytest], [[pruebas]] con [[unittest]].  ## Patrones y técnicas - [[CLI]] con [[argparse]] - [[asyncio]] / [[funciones]] [[async]…
- (nota · Kohei-Wada/taskdog) …[CLI] con [argparse], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async]…
