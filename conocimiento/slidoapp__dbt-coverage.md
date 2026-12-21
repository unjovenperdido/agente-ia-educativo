# slidoapp/dbt-coverage

- Estrellas: 242 · Licencia: MIT · Puntuación: 61.55
- Calidad medida (docs, tipos, tests): 59.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 5 archivos Python y 71 funciones. Patrones detectados: dataclasses, logging estructurado, pruebas con pytest.

## Patrones y técnicas
- dataclasses
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 110 avisos (más frecuentes: UP006 ×60, B008 ×11, LOG015 ×10)
- **bandit**: 57 problemas (alta 0, media 0, baja 57); reglas: B101 ×43, B607 ×6, B603 ×6
- **radon**: 3 bloques complejos (rango C o peor); la peor: from_dict (dbt_coverage/__init__.py) con 18
- **vulture**: 15 elementos sin usar (variable ×15)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.07s)

## Qué aprendí
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · ionelmc/pytest-benchmark) …[dataclasses] - [[logging]] [[estructurado]] - [[pruebas]] con [[pytest]]… - (nota · [pytest]-dev/[pytest]-cov) …[[pytest]]-bdd) …[[CLI]] con [[argparse]], [dataclasses], [[logging]] [[estructurado]], [[[pruebas]]] con [[[pytest]]], [[[pruebas]]] con…
- (nota · pytest-dev/pytest-bdd) …CLI con argparse, [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - CLI con argparse - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest]…
- (nota · samuelcolvin/dirty-equals) …[dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con unittest  ## Errores comunes encontrados…
