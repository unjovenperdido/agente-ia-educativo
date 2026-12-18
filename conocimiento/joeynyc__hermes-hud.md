# joeynyc/hermes-hud

- Estrellas: 958 · Licencia: MIT · Puntuación: 68.95
- Calidad medida (docs, tipos, tests): 62.8/100

## Qué hace y cómo está hecho
Este repositorio tiene 53 archivos Python y 445 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 243 avisos (más frecuentes: UP045 ×48, F401 ×48, I001 ×46)
- **bandit**: 429 problemas (alta 3, media 2, baja 424); reglas: B101 ×346, B311 ×19, B607 ×18
- **radon**: 36 bloques complejos (rango C o peor); la peor: _render_neofetch (hermes_hud/widgets/boot_screen.py) con 48
- **vulture**: 44 elementos sin usar (variable ×33, import ×11)

## Experimentos (prueba y error)
- `unittest` → **fail** (0.32s)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 3 problema(s) de severidad alta: 429 problemas (alta 3, media 2, baja 424); reglas: B101 ×346, B311 ×19, B607 ×18
- **complejidad**: Función con complejidad ciclomática 48: difícil de probar y mantener.
- **sin_pruebas**: El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · ggozad/oterm) …[CLI] con [argparse], [[asyncio]] / [[funciones]] [[async]], [[dataclasses]], [logging] [estructurado], [[pruebas]] con [[pytest]], [[pruebas]] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [[asyncio]] / [[funciones]] [[async]…
- (nota · tconbeer/harlequin) …[CLI] con [argparse], [CLI] con click, [asyncio] / [funciones] [async], [dataclasses], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [CLI] con…
- (nota · pikpikcu/airecon) …[CLI] con [argparse], [asyncio] / [funciones] [async], [dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async]…
