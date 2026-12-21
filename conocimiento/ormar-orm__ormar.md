# ormar-orm/ormar

- Estrellas: 1798 · Licencia: MIT · Puntuación: 80.28
- Calidad medida (docs, tipos, tests): 59.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 2110 funciones. Patrones detectados: asyncio / funciones async, dataclasses, pruebas con pytest.

## Patrones y técnicas
- asyncio / funciones async
- dataclasses
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 6712 problemas (alta 0, media 24, baja 6688); reglas: B101 ×6586, B311 ×47, B301 ×24
- **radon**: 172 bloques complejos (rango C o peor); la peor: test_inheritance_with_multi_relation (tests/test_inheritance_and_pydantic_generation/test_inheritance_concrete.py) con 56
- **vulture**: 31 elementos sin usar (variable ×30, import ×1)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.71s)
- `compileall` → **ok** (0.88s)
- `pytest` → **fail** (1.56s)
- `unittest` → **fail** (1.36s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 56: difícil de probar y mantener.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **dependencias**: Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements).
- **pruebas**: Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).

## Recuerdos relacionados (de repos anteriores)
- (nota · whitphx/streamlit-webrtc) …CLI con argparse, [asyncio] / [funciones] [async], [dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - CLI con argparse - [asyncio] / [funciones] [async]…
- (nota · pytest-dev/pytest-asyncio) …tts) …[[asyncio]]] / [[[funciones]]] [[[async]]], [dataclasses], [[pruebas]] con [[pytest]], [[pruebas]] con [unittest].  ## Patrones y técnicas - [[[asyncio]]] / [[[funciones]]] [[[async]]] - [dataclasses] - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest…
- (nota · jpjacobpadilla/Stealth-Requests) …[asyncio] / [funciones] [async], [dataclasses], [pruebas] con [pytest].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - [dataclasses] - [pruebas] con [pytest]  ## Errores comunes encontrados - Ninguno detectado  ## Experimentos (prueba…
