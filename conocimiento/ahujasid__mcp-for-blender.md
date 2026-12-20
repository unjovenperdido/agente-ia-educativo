# ahujasid/mcp-for-blender

- Estrellas: 40252 · Licencia: GPL-3.0 · Puntuación: 89.46
- Calidad medida (docs, tipos, tests): 56.2/100

## Qué hace y cómo está hecho
Este repositorio tiene 64 archivos Python y 2399 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, cliente HTTP con requests, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- cliente HTTP con requests
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- except: sin tipo (oculta errores): 6 vez/veces
- uso de eval/exec (riesgo de seguridad): 8 vez/veces

## Herramientas de análisis estático
- **ruff**: 792 avisos (más frecuentes: BLE001 ×380, RUF010 ×104, S110 ×44)
- **bandit**: 1993 problemas (alta 3, media 28, baja 1962); reglas: B101 ×1858, B110 ×44, B105 ×20
- **radon**: 220 bloques complejos (rango C o peor); la peor: poll (src/blender_mcp/generation.py) con 70
- **vulture**: 15 elementos sin usar (variable ×15)

## Experimentos (prueba y error)
- `compileall` → **ok** (0.4s)
- `import_smoke` → **fail** (0.57s)
- `import_smoke+stub` → **fail** (0.57s)
- `import_smoke+stub` → **fail** (0.56s)
- `unittest` → **fail** (0.05s)
- `pytest` → **fail** (11.63s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 3 problema(s) de severidad alta: 1993 problemas (alta 3, media 28, baja 1962); reglas: B101 ×1858, B110 ×44, B105 ×20
- **complejidad**: Función con complejidad ciclomática 70: difícil de probar y mantener.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **dependencias**: Falta el módulo 'requests'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **sin_pruebas**: El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.
- **dependencias**: Falta el módulo 'blender_mcp.config'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], [pruebas] con pytest, [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con…
- (nota · peternaame-boop/ytm-player) …[asyncio]]]]] / [[[[[funciones]]]]] [[[[[async]]]]… - (nota · D4Vinci/Scrapling) …[[[[CLI]]]] con [[[argparse]]], [[[[CLI]]]] con [[click]], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], [[[cliente]]] [[[HTTP]]] con [[[requests]]], [[[[dataclasses]]]], [[[[logging]]]] [[[[estructurado]]]], [[[[pruebas]]]… - (nota…
- (nota · aaravshah1311/Agent-2) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], [pruebas] con pytest, [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con…
