# Erotemic/xdoctest

- Estrellas: 221 · Licencia: Apache-2.0 · Puntuación: 79.56
- Calidad medida (docs, tipos, tests): 80.3/100

## Qué hace y cómo está hecho
Este repositorio tiene 85 archivos Python y 883 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 5 vez/veces
- except: sin tipo (oculta errores): 1 vez/veces
- uso de eval/exec (riesgo de seguridad): 6 vez/veces

## Herramientas de análisis estático
- **ruff**: 17 avisos (más frecuentes: F821 ×5, F401 ×5, I001 ×4)
- **bandit**: 818 problemas (alta 5, media 8, baja 805); reglas: B101 ×788, B110 ×7, B105 ×5
- **radon**: 50 bloques complejos (rango C o peor); la peor: run (src/xdoctest/doctest_example.py) con 71
- **vulture**: 12 elementos sin usar (variable ×12)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 5 problema(s) de severidad alta: 818 problemas (alta 5, media 8, baja 805); reglas: B101 ×788, B110 ×7, B105 ×5
- **complejidad**: Función con complejidad ciclomática 71: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · absadiki/subsai) …[dataclasses]], [[[[logging]]]] [[[[estructurado]]]], [[[[pruebas]]]] con [[pytest]], [[[[pruebas]]]] con [unittest]… - (nota · nazdridoy/kokoro-tts) …[[[CLI]]] con [[[argparse]]], [[[asyncio]]] / [[[funciones]]] [[[async]]], [[dataclasses]], [[[logging]]] [[[estructurado]]], [[[pruebas]]] con… 
- (nota · vitalik/django-ninja) …[dataclasses]]], [[[[[logging]]]]] [[[[[estructurado]]]]], [[[[[pruebas]]]]] con [[[pytest]]], [[[[[pruebas]]]]] con [[unittest]]… - (nota · nazdridoy/kokoro-tts) …[[[CLI]]] con [[[argparse]]], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], [[[dataclasses]]], [[[[logging]]]] [[[[estructurado]]]], [[[[pruebas]]]] con…
- (nota · smarie/python-pytest-cases) …[logging] [estructurado], [pruebas] con [pytest].  ## Patrones y técnicas - [CLI] con click - [asyncio] / [funciones] [async] - [logging] [estructurado] - [pruebas] con [pytest]  ## Errores comunes encontrados - [argumento] [mutable]…
