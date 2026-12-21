# assertpy/assertpy

- Estrellas: 531 · Licencia: BSD-3-Clause · Puntuación: 76.16
- Calidad medida (docs, tipos, tests): 54.6/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 10956 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, cliente HTTP con requests, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- cliente HTTP con requests
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 13 vez/veces
- argumento mutable por defecto (def f(x=[])): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 250 problemas (alta 0, media 36, baja 214); reglas: B101 ×112, B603 ×52, B404 ×32
- **radon**: 223 bloques complejos (rango C o peor); la peor: python_verdict (tests/chain_model.py) con 42
- **vulture**: 7 elementos sin usar (variable ×7)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.27s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 42: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], [pruebas] con pytest, [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con…
- (nota · peternaame-boop/ytm-player) …[asyncio]]]]] / [[[[[funciones]]]]] [[[[[async]]]]… - (nota · D4Vinci/Scrapling) …[[[[CLI]]]] con [[[argparse]]], [[[[CLI]]]] con [[click]], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], [[[cliente]]] [[[HTTP]]] con [[[requests]]], [[[[dataclasses]]]], [[[[logging]]]] [[[[estructurado]]]], [[[[pruebas]]]… - (nota…
- (nota · aaravshah1311/Agent-2) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], [pruebas] con pytest, [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con…
