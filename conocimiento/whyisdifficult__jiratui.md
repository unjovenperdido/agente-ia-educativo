# whyisdifficult/jiratui

- Estrellas: 1737 · Licencia: MIT · Puntuación: 79.43
- Calidad medida (docs, tipos, tests): 70.2/100

## Qué hace y cómo está hecho
Este repositorio tiene 171 archivos Python y 3054 funciones. Patrones detectados: CLI con click, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con click
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 3636 problemas (alta 0, media 2, baja 3634); reglas: B101 ×3612, B106 ×7, B112 ×5
- **radon**: 82 bloques complejos (rango C o peor); la peor: create_dynamic_widgets_for_updating_work_item (src/jiratui/widgets/work_item_details/factory.py) con 107
- **vulture**: 111 elementos sin usar (variable ×111)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 107: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con argparse, [asyncio] / [funciones] [async], cliente HTTP con requests, [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
- (nota · oss-invisible/playwright_mcp) …Scrapling) …[[CLI]] con [argparse], [[CLI]] con [[click]], [[[asyncio]]] / [[[funciones]]] [[[async]]], cliente HTTP con requests, [[dataclasses]], [[[logging]]] [[[estructurado]]], [[[pruebas]]] con [[pytest]], [[[pruebas]]] con [unittest]… - (nota…
- (nota · flyteorg/flytekit) …[CLI] con [click], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [click] - [asyncio] / [funciones] [async]…
