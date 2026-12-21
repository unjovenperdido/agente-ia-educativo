# level09/enferno

- Estrellas: 570 · Licencia: MIT · Puntuación: 76.79
- Calidad medida (docs, tipos, tests): 49.9/100

## Qué hace y cómo está hecho
Este repositorio tiene 28 archivos Python y 172 funciones. Patrones detectados: CLI con click, asyncio / funciones async, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con click
- asyncio / funciones async
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 182 problemas (alta 1, media 0, baja 181); reglas: B101 ×156, B105 ×15, B605 ×4
- **radon**: 2 bloques complejos (rango C o peor); la peor: oauth_logged_in (enferno/public/views.py) con 18
- **vulture**: 9 elementos sin usar (variable ×9)

## Experimentos (prueba y error)
- `unittest` → **sin_pruebas** (0.05s)
- `import_smoke` → **fail** (0.51s)
- `import_smoke+stub` → **fail** (0.51s)
- `pytest` → **fail** (0.48s)
- `compileall` → **ok** (0.08s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 182 problemas (alta 1, media 0, baja 181); reglas: B101 ×156, B105 ×15, B605 ×4
- **sin_pruebas**: El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.
- **dependencias**: Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements).
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).

## Recuerdos relacionados (de repos anteriores)
- (nota · pallets/click) …[click]) …[[CLI]] con [[click]], [asyncio] / [funciones] [async], [dataclasses], [[logging]] [[estructurado]], [[pruebas]] con [[pytest]], [[pruebas]] con [[unittest]].  ## Patrones y técnicas - [[CLI]] con [[click]] - [asyncio] / [funciones]…
- (nota · seapagan/fastapi-template) …[CLI] con [click], [asyncio] / [funciones] [async], dataclasses, [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [click] - [asyncio] / [funciones] [async]…
- (nota · lucafaggianelli/plombery) …[click]] - [[asyncio]] / [[funciones]] [[async]]… - (nota · pallets/[click]) …[[click]]) …[[[CLI]]] con [[[click]]], [[asyncio]] / [[funciones]] [[async]], [[dataclasses]], [[[logging]]] [[[estructurado]]], [[[pruebas]]] con [[[pytest]]], [[[pruebas]]] con [[unittest]].  ## Patrones…
