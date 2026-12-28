# caiovicentino/polymarket-mcp-server

- Estrellas: 787 · Licencia: MIT · Puntuación: 75.51
- Calidad medida (docs, tipos, tests): 63.9/100

## Qué hace y cómo está hecho
Este repositorio tiene 196 archivos Python y 3084 funciones. Patrones detectados: asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- except: sin tipo (oculta errores): 6 vez/veces

## Herramientas de análisis estático
- **ruff**: 26 avisos (más frecuentes: F401 ×18, E722 ×6, F841 ×2)
- **bandit**: 5194 problemas (alta 0, media 5, baja 5189); reglas: B101 ×4895, B105 ×99, B106 ×92
- **radon**: 128 bloques complejos (rango C o peor); la peor: deep_shutdown_analysis (shutdown_deep_analysis.py) con 49
- **vulture**: 94 elementos sin usar (variable ×94)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (1.47s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 49: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · 8go/matrix-commander) …[except]]]]: [[[[sin]]]] [[[[tipo]]]] ([[oculta… - (nota · sqlalchemy/alembic) …técnicas - [CLI] con [argparse] - [[asyncio]] / [[funciones]] [[async]] - [dataclasses] - [[logging]] [[estructurado]] - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## Errores…
- (nota · itamarst/crochet) …requests]]], [[[[logging]]]] [[[[estructurado]]]]… - (nota · dosisod/refurb) …técnicas - [[[asyncio]]] / [[[funciones]]] [[[async]]] - [[dataclasses]] - [[pruebas]] con [pytest] - [[pruebas]] con [[unittest]]  ## [[Errores]] comunes encontrados - [[[[except]]]]: [[[[sin]]]] [[[[tipo]]]] ([[[oculta…
- (nota · spyoungtech/ahk) …[pruebas] con [unittest].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [except]: [sin] [tipo]…
