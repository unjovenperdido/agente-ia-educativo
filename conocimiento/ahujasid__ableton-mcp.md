# ahujasid/ableton-mcp

- Estrellas: 3633 · Licencia: MIT · Puntuación: 80.57
- Calidad medida (docs, tipos, tests): 57.3/100

## Qué hace y cómo está hecho
Este repositorio tiene 52 archivos Python y 1043 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- except: sin tipo (oculta errores): 7 vez/veces

## Herramientas de análisis estático
- **ruff**: 972 avisos (más frecuentes: BLE001 ×261, RUF010 ×86, UP006 ×64)
- **bandit**: 538 problemas (alta 0, media 3, baja 535); reglas: B101 ×481, B110 ×39, B112 ×6
- **radon**: 78 bloques complejos (rango C o peor); la peor: _normalize_ops (MCP_Server/midi_preview.py) con 54
- **vulture**: 17 elementos sin usar (variable ×17)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.97s)
- `import_smoke+stub` → **fail** (0.97s)
- `compileall` → **ok** (0.27s)
- `pytest` → **ok** (3.18s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 54: difícil de probar y mantener.
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **exito**: La estrategia 'pytest' pasó (fuerza 1.0).

## Recuerdos relacionados (de repos anteriores)
- (nota · 8go/matrix-commander) …[estructurado]]]]  ## [Errores] comunes encontrados - [[[[except]]]]: [[[[sin]]]] [[[tipo]]] ([[oculta… - (nota · sqlalchemy/alembic) …técnicas - [[CLI]] con [[argparse]] - [[asyncio]] / [[funciones]] [[async]] - [dataclasses] - [[logging]] [[estructurado]] - [[pruebas]] con [[pytest]…
- (nota · sqlalchemy/alembic) …[CLI]] con [[argparse]] - [[asyncio]] / [[funciones]] [[async]] - [[dataclasses]] - [[logging]] [[estructurado]] - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## Errores comunes encontrados - [[except]]: [sin]… - (nota · [pytest]-dev/[pytest]…
- (nota · context-machine-lab/sleepless-agent) …[CLI]] con [[argparse]] - [[asyncio]] / [[funciones]] [[async]] - [cliente] [HTTP] con [requests] - [[dataclasses]] - [[logging]] [[estructurado]] - [pruebas] con [pytest] - [pruebas] con unittest  ## Errores comunes encontrados - [[except]]: [sin]…
