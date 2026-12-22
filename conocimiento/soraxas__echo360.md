# soraxas/echo360

- Estrellas: 349 · Licencia: MIT · Puntuación: 64.65
- Calidad medida (docs, tipos, tests): 20.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 16 archivos Python y 129 funciones. Patrones detectados: CLI con argparse, cliente HTTP con requests, logging estructurado.

## Patrones y técnicas
- CLI con argparse
- cliente HTTP con requests
- logging estructurado

## Errores comunes encontrados
- except: sin tipo (oculta errores): 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 192 avisos (más frecuentes: UP032 ×75, UP030 ×37, UP008 ×11)
- **bandit**: 6 problemas (alta 1, media 0, baja 5); reglas: B101 ×3, B202 ×1, B404 ×1
- **radon**: 7 bloques complejos (rango C o peor); la peor: download_transcript (echo360/videos.py) con 21
- **vulture**: 2 elementos sin usar (variable ×1, import ×1)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 6 problemas (alta 1, media 0, baja 5); reglas: B101 ×3, B202 ×1, B404 ×1
- **complejidad**: Función con complejidad ciclomática 21: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · sdaqo/anipy-cli) …[requests], dataclasses, [logging] [estructurado].  ## Patrones y técnicas - [CLI] con [argparse] - [cliente] [HTTP] con [requests] - dataclasses - [logging] [estructurado]  ## [Errores] comunes encontrados - [except]: [sin] [tipo] ([oculta]…
- (nota · xingag/spider_python) …[cliente]] [[HTTP]] con [[requests]] - [logging] [estructurado]  ## [[Errores]] comunes encontrados - [[except]]: [[sin]] [[tipo]] ([[oculta]]… - (nota · mezbaul-h/june) …[CLI]] con [argparse] - [[[asyncio]]] / [[[funciones]]] [[[async]]] - [[[cliente]…
- (nota · pystorm/streamparse) …y técnicas - [CLI] con [argparse] - [cliente] [HTTP] con [requests] - [logging] [estructurado] - pruebas con unittest  ## [Errores] comunes encontrados - [except]: [sin] [tipo] ([oculta] [errores]): 2 vez…
