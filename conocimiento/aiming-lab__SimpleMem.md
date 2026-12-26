# aiming-lab/SimpleMem

- Estrellas: 3897 · Licencia: MIT · Puntuación: 64.59
- Calidad medida (docs, tipos, tests): 84.9/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 2578 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, cliente HTTP con requests, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- cliente HTTP con requests
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- except: sin tipo (oculta errores): 12 vez/veces
- argumento mutable por defecto (def f(x=[])): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 5400 avisos (más frecuentes: UP006 ×1777, UP045 ×1169, BLE001 ×564)
- **bandit**: 978 problemas (alta 4, media 47, baja 927); reglas: B101 ×840, B110 ×30, B112 ×26
- **radon**: 370 bloques complejos (rango C o peor); la peor: _llm_diagnosis (simplemem/evolver/diagnosis.py) con 69
- **vulture**: 58 elementos sin usar (variable ×46, import ×12)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.22s)
- `import_smoke+stub` → **fail** (0.32s)
- `import_smoke+stub` → **fail** (0.32s)
- `compileall` → **ok** (1.97s)
- `pytest` → **fail** (0.47s)
- `pytest+stub` → **fail** (0.42s)
- `unittest` → **fail** (0.42s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 4 problema(s) de severidad alta: 978 problemas (alta 4, media 47, baja 927); reglas: B101 ×840, B110 ×30, B112 ×26
- **complejidad**: Función con complejidad ciclomática 69: difícil de probar y mantener.
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **dependencias**: Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements).
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], [pruebas] con pytest, [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con…
- (nota · peternaame-boop/ytm-player) …[asyncio]]]]] / [[[[[funciones]]]]] [[[[[async]]]]… - (nota · D4Vinci/Scrapling) …[[[[CLI]]]] con [[[argparse]]], [[[[CLI]]]] con [[click]], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], [[[cliente]]] [[[HTTP]]] con [[[requests]]], [[[[dataclasses]]]], [[[[logging]]]] [[[[estructurado]]]], [[[[pruebas]]]… - (nota…
- (nota · aaravshah1311/Agent-2) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], [pruebas] con pytest, [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con…
