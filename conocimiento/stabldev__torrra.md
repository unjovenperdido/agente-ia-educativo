# stabldev/torrra

- Estrellas: 1245 · Licencia: MIT · Puntuación: 86.26
- Calidad medida (docs, tipos, tests): 66.6/100

## Qué hace y cómo está hecho
Este repositorio tiene 69 archivos Python y 741 funciones. Patrones detectados: CLI con click, asyncio / funciones async, dataclasses, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con click
- asyncio / funciones async
- dataclasses
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 30 avisos (más frecuentes: I001 ×29, UP036 ×1)
- **bandit**: 932 problemas (alta 1, media 5, baja 926); reglas: B101 ×920, B608 ×2, B607 ×2
- **radon**: 35 bloques complejos (rango C o peor); la peor: get_torrent_status (src/torrra/core/download.py) con 51
- **vulture**: 9 elementos sin usar (variable ×9)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 932 problemas (alta 1, media 5, baja 926); reglas: B101 ×920, B608 ×2, B607 ×2
- **complejidad**: Función con complejidad ciclomática 51: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · dymmond/edgy) …[CLI] con [click], [asyncio] / [funciones] [async], [dataclasses], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [click] - [asyncio] / [funciones] [async] - [dataclasses] - [pruebas]…
- (nota · seapagan/fastapi-template) …[CLI] con [click], [asyncio] / [funciones] [async], [dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [click] - [asyncio] / [funciones] [async]…
- (nota · lucafaggianelli/plombery) …[pytest]], [[pruebas]] con [unittest].  ## Patrones y técnicas - [[CLI]] con [[click]] - [[asyncio]] / [[funciones]] [[async]]… - (nota · pallets/[click]) …[[click]]) …[[[CLI]]] con [[[click]]], [[asyncio]] / [[funciones]] [[async]], [[[dataclasses]…
