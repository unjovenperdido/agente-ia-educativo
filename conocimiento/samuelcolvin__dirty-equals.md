# samuelcolvin/dirty-equals

- Estrellas: 1014 · Licencia: MIT · Puntuación: 62.21
- Calidad medida (docs, tipos, tests): 58.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 27 archivos Python y 260 funciones. Patrones detectados: dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 75 avisos (más frecuentes: FA100 ×30, FURB167 ×15, RUF022 ×6)
- **bandit**: 188 problemas (alta 0, media 0, baja 188); reglas: B101 ×187, B105 ×1
- **radon**: 6 bloques complejos (rango C o peor); la peor: __init__ (dirty_equals/_numeric.py) con 15
- **vulture**: 5 elementos sin usar (variable ×3, import ×2)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.09s)

## Qué aprendí
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · ionelmc/pytest-benchmark) …[logging]] [[estructurado]] - [[pruebas]] con [[pytest]]… - (nota · [pytest]-dev/[pytest]-cov) …[[pytest]]-bdd) …[[CLI]] con [[argparse]], [dataclasses], [[logging]] [[estructurado]], [[[pruebas]]] con [[[pytest]]], [[[pruebas]]] con [[[unittest]…
- (nota · pytest-dev/pytest-bdd) …CLI con argparse, [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - CLI con argparse - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest]…
- (nota · pytest-dev/pytest-cov) …[dataclasses], [[logging]] [[estructurado]], [[[[pruebas]]]] con [[[[pytest]]]], [[[[pruebas]]]] con [[[[unittest]]]].  ## Patrones y técnicas - [[[CLI]]] con [argparse] - [dataclasses] - [[logging]] [[estructurado]] - [[[[pruebas]]]] con [[[[pytest]]… - (nota · [pytest]-dev…
