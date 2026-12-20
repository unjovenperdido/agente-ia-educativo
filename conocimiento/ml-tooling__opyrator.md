# ml-tooling/opyrator

- Estrellas: 3133 · Licencia: MIT · Puntuación: 72.21
- Calidad medida (docs, tipos, tests): 76.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 37 archivos Python y 110 funciones. Patrones detectados: asyncio / funciones async.

## Patrones y técnicas
- asyncio / funciones async

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 154 avisos (más frecuentes: UP006 ×65, BLE001 ×25, UP035 ×18)
- **bandit**: 34 problemas (alta 7, media 3, baja 24); reglas: B110 ×13, B602 ×8, B101 ×5
- **radon**: 6 bloques complejos (rango C o peor); la peor: _render_single_output (src/opyrator/ui/streamlit_ui.py) con 18
- **vulture**: 4 elementos sin usar (variable ×4)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.03s)
- `import_smoke+stub` → **fail** (0.03s)
- `compileall` → **ok** (0.05s)
- `pytest` → **ok** (0.37s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 7 problema(s) de severidad alta: 34 problemas (alta 7, media 3, baja 24); reglas: B110 ×13, B602 ×8, B101 ×5
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **exito**: La estrategia 'pytest' pasó (fuerza 1.0).

## Recuerdos relacionados (de repos anteriores)
- (nota · harry0703/AudioNotes) …0.3). - **[exito]**: La estrategia 'pytest' pasó (fuerza 1.0).  ## Recuerdos relacionados (de repos anteriores) - (nota · jfhbrook/pyee) …[[asyncio]] / [[funciones]] [[async]], dataclasses, [pruebas] con…
- (nota · ggozad/oterm) …[exito]**: La estrategia 'import_smoke' pasó (fuerza 0.7).  ## Recuerdos relacionados (de repos anteriores) - (nota · Aran404/SpotAPI) …CLI con argparse, [[asyncio]] / [[funciones]] [[async]], [dataclasses…
- (nota · LoRexxar/Kunlun-M) …CLI con argparse, [asyncio] / [funciones] [async], cliente HTTP con requests, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.  ## Patrones y técnicas - CLI con…
