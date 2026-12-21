# seapagan/fastapi-template

- Estrellas: 252 · Licencia: MIT · Puntuación: 66.74
- Calidad medida (docs, tipos, tests): 99.6/100

## Qué hace y cómo está hecho
Este repositorio tiene 136 archivos Python y 888 funciones. Patrones detectados: CLI con click, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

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
- **ruff**: 5 avisos (más frecuentes: ICN001 ×5)
- **bandit**: 1430 problemas (alta 2, media 2, baja 1426); reglas: B101 ×1297, B105 ×115, B106 ×9
- **radon**: 11 bloques complejos (rango C o peor); la peor: get_jwt_user (app/managers/auth.py) con 20
- **vulture**: 8 elementos sin usar (variable ×7, import ×1)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 2 problema(s) de severidad alta: 1430 problemas (alta 2, media 2, baja 1426); reglas: B101 ×1297, B105 ×115, B106 ×9
- **complejidad**: Función con complejidad ciclomática 20: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · lucafaggianelli/plombery) …[click]] - [[asyncio]] / [[funciones]] [[async]]… - (nota · pallets/[click]) …[[click]]) …[[[CLI]]] con [[[click]]], [[asyncio]] / [[funciones]] [[async]], [[[dataclasses]]], [[[logging]]] [[[estructurado]]], [[[pruebas]]] con [[[pytest]]], [[[pruebas]]] con [[unittest]].  ## Patrones…
- (nota · dymmond/edgy) …[click]] - [[asyncio]] / [[funciones]] [[async]]… - (nota · pallets/[click]) …[[click]]) …[[[CLI]]] con [[[click]]], [[asyncio]] / [[funciones]] [[async]], [[[dataclasses]]], [[logging]] [[estructurado]], [[[pruebas]]] con [[[pytest]]], [[[pruebas]]] con [[[unittest]]].  ## Patrones…
- (nota · pallets/click) …[click]) …[[CLI]] con [[click]], [asyncio] / [funciones] [async], [[dataclasses]], [[logging]] [[estructurado]], [[pruebas]] con [[pytest]], [[pruebas]] con [[unittest]].  ## Patrones y técnicas - [[CLI]] con [[click]] - [asyncio] / [funciones]…
