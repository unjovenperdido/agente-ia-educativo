# timofurrer/w1thermsensor

- Estrellas: 514 · Licencia: MIT · Puntuación: 81.17
- Calidad medida (docs, tipos, tests): 70.0/100

## Qué hace y cómo está hecho
Este repositorio tiene 20 archivos Python y 124 funciones. Patrones detectados: CLI con click, asyncio / funciones async, dataclasses, pruebas con pytest.

## Patrones y técnicas
- CLI con click
- asyncio / funciones async
- dataclasses
- pruebas con pytest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 1 avisos (más frecuentes: I001 ×1)
- **bandit**: 108 problemas (alta 2, media 4, baja 102); reglas: B101 ×96, B604 ×3, B602 ×2
- **radon**: 1 bloques complejos (rango C o peor); la peor: get (src/w1thermsensor/cli.py) con 11
- **vulture**: 1 elementos sin usar (variable ×1)

## Experimentos (prueba y error)
- `unittest` → **sin_pruebas** (0.05s)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 2 problema(s) de severidad alta: 108 problemas (alta 2, media 4, baja 102); reglas: B101 ×96, B604 ×3, B602 ×2
- **sin_pruebas**: El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · anze3db/django-tui) …[pruebas] con [pytest].  ## Patrones y técnicas - [CLI] con argparse - [asyncio] / [funciones] [async] - [dataclasses] - [pruebas] con [pytest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo]…
- (nota · ManiMozaffar/aioclock) …[uso]]]]] de [[[[[eval]]]]]/[[[[[exec]]]]] ([[[[[riesgo]]]]… - (nota · [[[pytest]]]-dev/[[[pytest]]]) …[[argparse]] - [[[asyncio]]] / [[[funciones]]] [[[async]]] - cliente HTTP con requests - [[[[dataclasses]]]] - [[logging]] [[estructurado]] - [[[[pruebas]]]] con [[[[pytest]]]] - [[[[pruebas]…
- (nota · browser-use/browser-use) …[pytest].  ## Patrones y técnicas - [CLI] con argparse - [asyncio] / [funciones] [async] - [dataclasses] - logging estructurado - [pruebas] con [pytest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo]…
