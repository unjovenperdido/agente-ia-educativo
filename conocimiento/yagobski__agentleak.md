# yagobski/agentleak

- Estrellas: 416 · Licencia: MIT · Puntuación: 83.27
- Calidad medida (docs, tipos, tests): 61.7/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 2628 funciones. Patrones detectados: CLI con argparse, CLI con click, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- CLI con click
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 4 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 4317 problemas (alta 1, media 26, baja 4290); reglas: B101 ×4113, B105 ×84, B603 ×29
- **radon**: 285 bloques complejos (rango C o peor); la peor: summarize (src/agentleak/research/summary.py) con 99
- **vulture**: 16 elementos sin usar (variable ×16)

## Experimentos (prueba y error)
- `pytest` → **timeout** (20.01s)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 4317 problemas (alta 1, media 26, baja 4290); reglas: B101 ×4113, B105 ×84, B603 ×29
- **complejidad**: Función con complejidad ciclomática 99: difícil de probar y mantener.
- **timeout**: Superó 20.01s: probablemente un bucle infinito, espera de entrada del usuario o proceso demasiado lento.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], cliente HTTP con requests, [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
- (nota · oss-invisible/playwright_mcp) …Scrapling) …[[CLI]] con [[argparse]], [[CLI]] con [[click]], [[[asyncio]]] / [[[funciones]]] [[[async]]], cliente HTTP con requests, [[dataclasses]], [[[logging]]] [[[estructurado]]], [[[pruebas]]] con [[pytest]], [[[pruebas]]] con [unittest]… - (nota…
- (nota · ImKKingshuk/LockKnife) …[CLI] con [argparse], [CLI] con [click], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse]…
