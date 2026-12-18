# tconbeer/harlequin

- Estrellas: 6569 · Licencia: MIT · Puntuación: 75.49
- Calidad medida (docs, tipos, tests): 84.7/100

## Qué hace y cómo está hecho
Este repositorio tiene 176 archivos Python y 3262 funciones. Patrones detectados: CLI con argparse, CLI con click, asyncio / funciones async, dataclasses, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- CLI con click
- asyncio / funciones async
- dataclasses
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 3811 problemas (alta 4, media 41, baja 3766); reglas: B101 ×3700, B603 ×21, B608 ×19
- **radon**: 48 bloques complejos (rango C o peor); la peor: test_toggle_full_screen (tests/functional_tests/test_layout.py) con 57
- **vulture**: 57 elementos sin usar (variable ×55, import ×2)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 4 problema(s) de severidad alta: 3811 problemas (alta 4, media 41, baja 3766); reglas: B101 ×3700, B603 ×21, B608 ×19
- **complejidad**: Función con complejidad ciclomática 57: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · whyisdifficult/jiratui) …Scrapling) …[[[CLI]]] con [[argparse]], [[[CLI]]] con [[[click]]], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], cliente HTTP con requests, [[[dataclasses]]], [[[logging]]] [[[estructurado]]], [[[[pruebas]]]] con [[[pytest]]], [[[[pruebas]]]] con [[unittest]]… - (nota…
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], cliente HTTP con requests, [dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
- (nota · oss-invisible/playwright_mcp) …Scrapling) …[[CLI]] con [[argparse]], [[CLI]] con [[click]], [[[asyncio]]] / [[[funciones]]] [[[async]]], cliente HTTP con requests, [[dataclasses]], [[logging]] [[estructurado]], [[[pruebas]]] con [[pytest]], [[[pruebas]]] con [unittest]… - (nota…
