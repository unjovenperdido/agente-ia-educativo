# Mause/duckdb_engine

- Estrellas: 498 · Licencia: MIT · Puntuación: 76.18
- Calidad medida (docs, tipos, tests): 72.1/100

## Qué hace y cómo está hecho
Este repositorio tiene 14 archivos Python y 142 funciones. Patrones detectados: logging estructurado, pruebas con pytest.

## Patrones y técnicas
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 97 problemas (alta 0, media 1, baja 96); reglas: B101 ×93, B311 ×2, B105 ×1
- **radon**: 1 bloques complejos (rango C o peor); la peor: test_all_types_reflection (duckdb_engine/tests/test_datatypes.py) con 11
- **vulture**: 3 elementos sin usar (variable ×3)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.37s)
- `import_smoke+stub` → **fail** (0.36s)
- `import_smoke+stub` → **fail** (0.36s)
- `compileall` → **ok** (0.07s)
- `pytest` → **fail** (1.65s)
- `unittest` → **fail** (0.75s)

## Qué aprendí
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **dependencias**: Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements).
- **pruebas**: Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).

## Recuerdos relacionados (de repos anteriores)
- (nota · a5chin/python-uv) …[logging] [estructurado], [pruebas] con [pytest].  ## Patrones y técnicas - [logging] [estructurado] - [pruebas] con [pytest]  ## Errores comunes encontrados - Ninguno detectado  ## Herramientas de análisis estático - **ruff**: 0…
- (nota · syrupy-project/syrupy) …se probó con un stub.  ## Recuerdos relacionados (de repos anteriores) - (nota · [pytest]-dev/[pytest]-bdd) …[CLI] con [argparse], [dataclasses], [logging] [estructurado], [[pruebas]] con [[pytest]…
- (nota · FactoryBoy/factory_boy) …argparse], [[dataclasses]], [[logging]] [[estructurado]], [[[pruebas]]] con [[pytest]], [[[pruebas]]] con [[unittest]].  ## Patrones y técnicas - [CLI] con [argparse] - [[dataclasses]] - [[logging]] [[estructurado]] - [[[pruebas]]] con [[pytest]]… - (nota… - (nota…
