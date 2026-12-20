# itamarst/eliot

- Estrellas: 1189 · Licencia: Apache-2.0 · Puntuación: 71.25
- Calidad medida (docs, tipos, tests): 61.9/100

## Qué hace y cómo está hecho
Este repositorio tiene 67 archivos Python y 912 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, cliente HTTP con requests, dataclasses, logging estructurado, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- cliente HTTP con requests
- dataclasses
- logging estructurado
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 4 vez/veces
- except: sin tipo (oculta errores): 13 vez/veces

## Herramientas de análisis estático
- **ruff**: 271 avisos (más frecuentes: I001 ×76, UP004 ×28, UP031 ×25)
- **bandit**: 36 problemas (alta 2, media 12, baja 22); reglas: B603 ×8, B607 ×5, B404 ×4
- **radon**: 3 bloques complejos (rango C o peor); la peor: json_default (eliot/json.py) con 29
- **vulture**: 8 elementos sin usar (variable ×7, import ×1)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.07s)
- `compileall` → **ok** (0.11s)
- `pytest` → **fail** (0.91s)
- `unittest` → **fail** (0.07s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 2 problema(s) de severidad alta: 36 problemas (alta 2, media 12, baja 22); reglas: B603 ×8, B607 ×5, B404 ×4
- **complejidad**: Función con complejidad ciclomática 29: difícil de probar y mantener.
- **dependencias**: Falta el módulo 'eliot._version'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **dependencias**: Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements).
- **dependencias**: Falta el módulo 'eliot._version'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], [pruebas] con pytest, [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con…
- (nota · peternaame-boop/ytm-player) …[asyncio]]]]] / [[[[[funciones]]]]] [[[[[async]]]]… - (nota · D4Vinci/Scrapling) …[[[[CLI]]]] con [[[argparse]]], [[[[CLI]]]] con [[click]], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], [[[cliente]]] [[[HTTP]]] con [[[requests]]], [[[[dataclasses]]]], [[[[logging]]]] [[[[estructurado]]]], [[[[pruebas]]]… - (nota…
- (nota · aaravshah1311/Agent-2) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], [pruebas] con pytest, [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con…
