# vibber-ai/fastapi-azure-auth

- Estrellas: 680 · Licencia: MIT · Puntuación: 58.12
- Calidad medida (docs, tipos, tests): 59.2/100

## Qué hace y cómo está hecho
Este repositorio tiene 43 archivos Python y 184 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, logging estructurado, pruebas con pytest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 32 avisos (más frecuentes: SIM117 ×16, B008 ×7, RUF100 ×3)
- **bandit**: 196 problemas (alta 0, media 0, baja 196); reglas: B101 ×186, B105 ×9, B106 ×1
- **radon**: 2 bloques complejos (rango C o peor); la peor: __call__ (fastapi_azure_auth/auth.py) con 21
- **vulture**: 154 elementos sin usar (variable ×154)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.43s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 21: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · Kohei-Wada/taskdog) …[CLI] con [argparse], [asyncio] / [funciones] [async], dataclasses, [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async]…
- (nota · fastapi/asyncer) …[CLI] con [argparse], [[asyncio]] / [[funciones]] [[async]], [dataclasses], [[logging]] [[estructurado]], [[pruebas]] con [[pytest]], [[pruebas]] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [[asyncio]] / [[funciones]] [[async]…
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], cliente HTTP con requests, dataclasses, [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con…
