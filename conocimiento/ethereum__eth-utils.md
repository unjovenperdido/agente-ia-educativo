# ethereum/eth-utils

- Estrellas: 330 · Licencia: MIT · Puntuación: 56.77
- Calidad medida (docs, tipos, tests): 61.8/100

## Qué hace y cómo está hecho
Este repositorio tiene 77 archivos Python y 346 funciones. Patrones detectados: dataclasses, logging estructurado, pruebas con pytest.

## Patrones y técnicas
- dataclasses
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 360 avisos (más frecuentes: F401 ×189, RUF100 ×42, I001 ×39)
- **bandit**: 220 problemas (alta 0, media 2, baja 218); reglas: B101 ×206, B603 ×4, B105 ×4
- **radon**: 4 bloques complejos (rango C o peor); la peor: filter_abi_by_type (eth_utils/abi.py) con 19
- **vulture**: 64 elementos sin usar (import ×57, variable ×7)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.25s)
- `import_smoke+stub` → **fail** (0.26s)
- `compileall` → **ok** (0.08s)
- `pytest` → **fail** (0.27s)
- `unittest` → **fail** (0.07s)

## Qué aprendí
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **dependencias**: Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements).
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.

## Recuerdos relacionados (de repos anteriores)
- (nota · lopes/netbox-scanner) …anteriores) - (nota · [pytest]-dev/[pytest]) …[CLI] con [argparse], asyncio / funciones async, [cliente] [HTTP] con [requests], [dataclasses], [[logging]] [[estructurado]], [[pruebas]] con [pytest], [[pruebas]] con [unittest…
- (nota · pndurette/gTTS) …argparse, [dataclasses], [[logging]] [[estructurado]], [[[pruebas]]] con [[[pytest]]], [[[pruebas]]] con [[unittest]].  ## Patrones y técnicas - [[CLI]] con argparse - [dataclasses] - [[logging]] [[estructurado]] - [[[pruebas]]] con [[[pytest]]… - (nota · tach…
- (nota · syrupy-project/syrupy) …se probó con un stub.  ## Recuerdos relacionados (de repos anteriores) - (nota · [pytest]-dev/[pytest]-bdd) …[CLI] con [argparse], [[dataclasses]], [logging] [estructurado], [[pruebas]] con [[pytest]…
