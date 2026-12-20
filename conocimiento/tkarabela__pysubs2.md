# tkarabela/pysubs2

- Estrellas: 469 · Licencia: MIT · Puntuación: 81.03
- Calidad medida (docs, tipos, tests): 76.9/100

## Qué hace y cómo está hecho
Este repositorio tiene 44 archivos Python y 367 funciones. Patrones detectados: CLI con argparse, dataclasses, logging estructurado, pruebas con pytest.

## Patrones y técnicas
- CLI con argparse
- dataclasses
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 371 problemas (alta 0, media 1, baja 370); reglas: B101 ×361, B405 ×3, B603 ×3
- **radon**: 15 bloques complejos (rango C o peor); la peor: equals (pysubs2/ssafile.py) con 25
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.08s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 25: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · ionelmc/pytest-benchmark) …[argparse]] - [dataclasses] - [[logging]] [[estructurado]] - [[pruebas]] con [[pytest]]… - (nota · [pytest]-dev/[pytest]-cov) …[[pytest]]-bdd) …[[[CLI]]] con [[[argparse]]], [dataclasses], [[logging]] [[estructurado]], [[[pruebas]]] con [[[pytest]]], [[[pruebas]…
- (nota · MemPalace/mempalace) …[CLI] con [argparse], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest]…
- (nota · fastapi/typer) …[pytest]-benchmark) …[[logging]]] [[[estructurado]]] - [[[pruebas]]] con [[[pytest]]]… - (nota · [[pytest]]-dev/[[pytest]]-cov) …[[[pytest]]]-bdd) …[[[CLI]]] con [[[argparse]]], [[dataclasses]], [[[logging]]] [[[estructurado]]], [[[[pruebas]]]] con [[[[pytest]]]], [[[[pruebas]…
