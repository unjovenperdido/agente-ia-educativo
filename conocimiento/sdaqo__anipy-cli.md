# sdaqo/anipy-cli

- Estrellas: 533 · Licencia: GPL-3.0 · Puntuación: 80.53
- Calidad medida (docs, tipos, tests): 51.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 56 archivos Python y 454 funciones. Patrones detectados: CLI con argparse, cliente HTTP con requests, dataclasses, logging estructurado.

## Patrones y técnicas
- CLI con argparse
- cliente HTTP con requests
- dataclasses
- logging estructurado

## Errores comunes encontrados
- except: sin tipo (oculta errores): 4 vez/veces
- argumento mutable por defecto (def f(x=[])): 5 vez/veces

## Herramientas de análisis estático
- **ruff**: 4 avisos (más frecuentes: ANN001 ×3, F841 ×1)
- **bandit**: 37 problemas (alta 2, media 1, baja 34); reglas: B101 ×22, B603 ×5, B404 ×3
- **radon**: 19 bloques complejos (rango C o peor); la peor: _choose_latest (cli/src/anipy_cli/menus/anilist_menu.py) con 27
- **vulture**: 3 elementos sin usar (import ×3)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 2 problema(s) de severidad alta: 37 problemas (alta 2, media 1, baja 34); reglas: B101 ×22, B603 ×5, B404 ×3
- **complejidad**: Función con complejidad ciclomática 27: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · xingag/spider_python) …[CLI]] con [argparse] - [[[asyncio]]] / [[[funciones]]] [[[async]]] - [[[cliente]]] [[[HTTP]]] con [[[requests]]] - [dataclasses] - [[[logging]]] [[[estructurado]]]  ## [[Errores]] comunes encontrados - [[[[except]]]]: [[[[sin]]]] [[[[tipo]]]] ([[[[oculta]]]… - (nota · Matteo842/SaveState) …[[estructurado]…
- (nota · Matteo842/SaveState) …[requests], [dataclasses], [logging] [estructurado].  ## Patrones y técnicas - [CLI] con [argparse] - [cliente] [HTTP] con [requests] - [dataclasses] - [logging] [estructurado]  ## Errores comunes encontrados - [except]: [sin] [tipo] ([oculta]…
- (nota · 7836246/gpt-auto-register) …[requests]], [[dataclasses]], [[logging]] [[estructurado]].  ## Patrones y técnicas - [CLI] con [argparse] - [[cliente]] [[HTTP]] con [[requests]] - [[dataclasses]] - [[logging]] [[estructurado]]  ## [Errores] comunes encontrados - [[except]]: [[sin]] [[tipo]] ([[oculta]]… 
