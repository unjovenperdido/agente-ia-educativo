# RightTyper/RightTyper

- Estrellas: 362 · Licencia: Apache-2.0 · Puntuación: 80.38
- Calidad medida (docs, tipos, tests): 62.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 49 archivos Python y 1351 funciones. Patrones detectados: CLI con click, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con click
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- except: sin tipo (oculta errores): 13 vez/veces
- uso de eval/exec (riesgo de seguridad): 3 vez/veces

## Herramientas de análisis estático
- **ruff**: 311 avisos (más frecuentes: I001 ×87, F541 ×46, F401 ×28)
- **bandit**: 1560 problemas (alta 0, media 5, baja 1555); reglas: B101 ×1531, B311 ×6, B110 ×6
- **radon**: 70 bloques complejos (rango C o peor); la peor: lub (righttyper/generalize.py) con 120
- **vulture**: 14 elementos sin usar (variable ×11, import ×3)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.07s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 120: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · andrefetch/postal) …[async]]], [[[[dataclasses]]]], [[[[logging]]]] [[[[estructurado]]]], [[[[pruebas]]… - (nota · seapagan/fastapi-template) …[[CLI]] con [[click]], [[asyncio]] / [[funciones]] [[async]], [[dataclasses]], [[logging]] [[estructurado]], [[pruebas]] con [pytest], [[pruebas]] con [[unittest]…
- (nota · obsei/obsei) …[CLI] con [click], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [click] - [asyncio] / [funciones] [async]…
- (nota · jackwener/bilibili-cli) …[click]]] - [[[asyncio]]] / [[[funciones]]] [[[async]]]… - (nota · pallets/[[click]]) …[[[click]]]) …[[[[CLI]]]] con [[[[click]]]], [[[asyncio]]] / [[[funciones]]] [[[async]]], [[[dataclasses]]], [[[[logging]]]] [[[[estructurado]]]], [[[[pruebas]]]] con [[[[pytest]]]], [[[[pruebas]]]] con [[[unittest]]].  ## Patrones…
