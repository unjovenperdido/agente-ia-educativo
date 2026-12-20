# andfanilo/streamlit-drawable-canvas

- Estrellas: 668 · Licencia: MIT · Puntuación: 70.01
- Calidad medida (docs, tipos, tests): 65.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 30 archivos Python y 180 funciones. Patrones detectados: CLI con argparse, cliente HTTP con requests, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- cliente HTTP con requests
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 1 avisos (más frecuentes: EXE001 ×1)
- **bandit**: 267 problemas (alta 1, media 0, baja 266); reglas: B101 ×261, B404 ×2, B603 ×2
- **radon**: 2 bloques complejos (rango C o peor); la peor: st_canvas (streamlit_drawable_canvas/__init__.py) con 16
- **vulture**: 3 elementos sin usar (variable ×3)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.26s)
- `unittest` → **fail** (0.26s)
- `compileall` → **ok** (0.05s)
- `pytest` → **fail** (0.63s)
- `pytest+stub` → **fail** (0.63s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 267 problemas (alta 1, media 0, baja 266); reglas: B101 ×261, B404 ×2, B603 ×2
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **pruebas**: Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.

## Recuerdos relacionados (de repos anteriores)
- (nota · lopes/netbox-scanner) …[CLI]] con [[argparse]], [[cliente]] [[HTTP]] con [[requests]], [logging] [estructurado], [[pruebas]] con [pytest], [[pruebas]] con [[unittest]].  ## Patrones y técnicas - [[CLI]] con [[argparse]] - [[cliente]] [[HTTP]] con…
- (nota · aaravshah1311/Agent-2) …[CLI] con [argparse], asyncio / funciones async, [cliente] [HTTP] con [requests], dataclasses, logging estructurado, [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
- (nota · pytest-dev/pytest) …[CLI] con [argparse], asyncio / funciones async, [cliente] [HTTP] con [requests], dataclasses, logging estructurado, [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
