# opengeos/leafmap

- Estrellas: 3822 · Licencia: MIT · Puntuación: 82.51
- Calidad medida (docs, tipos, tests): 74.7/100

## Qué hace y cómo está hecho
Este repositorio tiene 51 archivos Python y 1359 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, cliente HTTP con requests, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- cliente HTTP con requests
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 142 vez/veces
- except: sin tipo (oculta errores): 8 vez/veces

## Herramientas de análisis estático
- **ruff**: 4419 avisos (más frecuentes: UP045 ×1588, UP006 ×642, F401 ×334)
- **bandit**: 426 problemas (alta 25, media 106, baja 295); reglas: B101 ×212, B113 ×64, B608 ×31
- **radon**: 199 bloques complejos (rango C o peor); la peor: init_duckdb_tiles (leafmap/common.py) con 97
- **vulture**: 98 elementos sin usar (import ×88, variable ×10)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (1.29s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 25 problema(s) de severidad alta: 426 problemas (alta 25, media 106, baja 295); reglas: B101 ×212, B113 ×64, B608 ×31
- **complejidad**: Función con complejidad ciclomática 97: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], dataclasses, [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con…
- (nota · peternaame-boop/ytm-player) …[pytest]) …[[asyncio]]]]] / [[[[[funciones]]]]] [[[[[async]]]]… - (nota · D4Vinci/Scrapling) …[[[[CLI]]]] con [[[argparse]]], [[[[CLI]]]] con [[click]], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], [[[cliente]]] [[[HTTP]]] con [[[requests]]], [[[dataclasses]]], [[[[logging]]]] [[[[estructurado]]]], [[[[pruebas]…
- (nota · aaravshah1311/Agent-2) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], dataclasses, [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con…
