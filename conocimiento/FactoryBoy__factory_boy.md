# FactoryBoy/factory_boy

- Estrellas: 3812 · Licencia: MIT · Puntuación: 58.39
- Calidad medida (docs, tipos, tests): 45.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 61 archivos Python y 872 funciones. Patrones detectados: dataclasses, logging estructurado, pruebas con unittest.

## Patrones y técnicas
- dataclasses
- logging estructurado
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 224 avisos (más frecuentes: UP031 ×89, F401 ×51, C408 ×25)
- **bandit**: 15 problemas (alta 0, media 0, baja 15); reglas: B101 ×7, B105 ×4, B311 ×4
- **radon**: 1 bloques complejos (rango C o peor); la peor: parse_declarations (factory/builder.py) con 11
- **vulture**: 6 elementos sin usar (variable ×6)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.58s)
- `compileall` → **ok** (0.14s)
- `unittest` → **fail** (0.81s)
- `pytest` → **fail** (0.79s)
- `pytest+stub` → **fail** (0.79s)

## Qué aprendí
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **pruebas**: Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).
- **dependencias**: Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements).

## Recuerdos relacionados (de repos anteriores)
- (nota · syrupy-project/syrupy) …con [argparse], [[dataclasses]], [logging] [estructurado], [[pruebas]] con [pytest], [[pruebas]] con [[unittest]].  ## Patrones y técnicas - [CLI] con [argparse] - [[dataclasses]] - [logging] [estructurado] - [[pruebas]] con [pytest]… - (nota…
- (nota · TheR1D/shell_gpt) …con argparse, [dataclasses], [logging] [estructurado], [[pruebas]] con [pytest], [[pruebas]] con [[unittest]].  ## Patrones y técnicas - [CLI] con argparse - [dataclasses] - [logging] [estructurado] - [[pruebas]] con [pytest]… - (nota…
- (nota · pndurette/gTTS) …con argparse, [dataclasses], [[logging]] [[estructurado]], [[[pruebas]]] con [[pytest]], [[[pruebas]]] con [[[unittest]]].  ## Patrones y técnicas - [[CLI]] con argparse - [dataclasses] - [[logging]] [[estructurado]] - [[[pruebas]]] con [[pytest]… - (nota…
