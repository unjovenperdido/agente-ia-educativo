# toki-plus/video-mover

- Estrellas: 660 · Licencia: MIT · Puntuación: 76.55
- Calidad medida (docs, tipos, tests): 36.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 39 archivos Python y 117 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, cliente HTTP con requests, logging estructurado.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- cliente HTTP con requests
- logging estructurado

## Errores comunes encontrados
- archivo con error de sintaxis: 1 vez/veces
- except: sin tipo (oculta errores): 12 vez/veces

## Herramientas de análisis estático
- **ruff**: 202 avisos (más frecuentes: LOG015 ×56, TRY004 ×22, I001 ×21)
- **bandit**: 15 problemas (alta 0, media 5, baja 10); reglas: B311 ×4, B603 ×4, B306 ×3
- **radon**: 3 bloques complejos (rango C o peor); la peor: main (Upload/cli_main.py) con 19
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `compileall` → **ok** (0.09s)
- `import_smoke` → **fail** (0.36s)

## Qué aprendí
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.

## Recuerdos relacionados (de repos anteriores)
- (nota · aaravshah1311/Agent-2) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], dataclasses, [logging] [estructurado], pruebas con pytest, pruebas con unittest.  ## Patrones y técnicas - [CLI] con…
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], dataclasses, [logging] [estructurado], pruebas con pytest, pruebas con unittest.  ## Patrones y técnicas - [CLI] con…
- (nota · peternaame-boop/ytm-player) …pytest) …[[asyncio]]]]] / [[[[[funciones]]]]] [[[[[async]]]]… - (nota · D4Vinci/Scrapling) …[[[[CLI]]]] con [[[argparse]]], [[[[CLI]]]] con [[click]], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], [[[cliente]]] [[[HTTP]]] con [[[requests]]], [[[dataclasses]]], [[[[logging]]]] [[[[estructurado]]]], [[[pruebas…
