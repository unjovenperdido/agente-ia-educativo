# wistbean/learn_python3_spider

- Estrellas: 22367 · Licencia: MIT · Puntuación: 90.72
- Calidad medida (docs, tipos, tests): 53.0/100

## Qué hace y cómo está hecho
Este repositorio tiene 199 archivos Python y 3129 funciones. Patrones detectados: CLI con argparse, CLI con click, cliente HTTP con requests, logging estructurado.

## Patrones y técnicas
- CLI con argparse
- CLI con click
- cliente HTTP con requests
- logging estructurado

## Errores comunes encontrados
- archivo con error de sintaxis: 1 vez/veces
- except: sin tipo (oculta errores): 15 vez/veces
- uso de eval/exec (riesgo de seguridad): 11 vez/veces
- argumento mutable por defecto (def f(x=[])): 4 vez/veces

## Herramientas de análisis estático
- **ruff**: 76 avisos (más frecuentes: W605 ×16, I001 ×12, UP031 ×12)
- **bandit**: 1357 problemas (alta 81, media 184, baja 1092); reglas: B101 ×854, B324 ×55, B110 ×51
- **radon**: 642 bloques complejos (rango C o peor); la peor: __call__ (stackoverflow/venv/lib/python3.6/site-packages/pyasn1/codec/ber/decoder.py) con 92
- **vulture**: 184 elementos sin usar (variable ×161, import ×23)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.05s)
- `compileall` → **fail** (3.75s)
- `pytest` → **sin_pruebas** (0.25s)
- `unittest` → **sin_pruebas** (0.05s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 81 problema(s) de severidad alta: 1357 problemas (alta 81, media 184, baja 1092); reglas: B101 ×854, B324 ×55, B110 ×51
- **complejidad**: Función con complejidad ciclomática 92: difícil de probar y mantener.
- **dependencias**: Falta el módulo 'requests'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **sin_pruebas**: El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.
- **sin_pruebas**: El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.

## Recuerdos relacionados (de repos anteriores)
- (nota · aaravshah1311/Agent-2) …[argparse]]] - [[[asyncio]]] / [[[funciones]]] [[[async]]… - (nota · D4Vinci/Scrapling) …[[[CLI]]] con [[[argparse]]], [[[CLI]]] con [[click]], [[asyncio]] / [[funciones]] [[async]], [[cliente]] [[HTTP]] con [[requests]], [[dataclasses]], [[[logging]]] [[[estructurado]]], [[pruebas…
- (nota · context-machine-lab/sleepless-agent) …[requests], dataclasses, [logging] [estructurado].  ## Patrones y técnicas - [CLI] con [argparse] - asyncio / funciones async - [cliente] [HTTP] con [requests] - dataclasses - [logging] [estructurado]  ## Errores comunes encontrados - [except]…
- (nota · pytest-dev/pytest) …[argparse]]] - [[[asyncio]]] / [[[funciones]]] [[[async]]… - (nota · D4Vinci/Scrapling) …[[[CLI]]] con [[[argparse]]], [[[CLI]]] con [[click]], [[asyncio]] / [[funciones]] [[async]], [[cliente]] [[HTTP]] con [[requests]], [[dataclasses]], [[[logging]]] [[[estructurado]]], [[pruebas…
