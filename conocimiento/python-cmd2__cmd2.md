# python-cmd2/cmd2

- Estrellas: 692 · Licencia: MIT · Puntuación: 84.88
- Calidad medida (docs, tipos, tests): 81.3/100

## Qué hace y cómo está hecho
Este repositorio tiene 115 archivos Python y 4150 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 3 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 4388 problemas (alta 3, media 29, baja 4356); reglas: B101 ×4295, B108 ×25, B404 ×23
- **radon**: 103 bloques complejos (rango C o peor); la peor: test_pipeline_stops_with_cmd2_and_returns_terminal (tests/test_pipeline_job_control.py) con 45
- **vulture**: 33 elementos sin usar (variable ×32, import ×1)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.3s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 3 problema(s) de severidad alta: 4388 problemas (alta 3, media 29, baja 4356); reglas: B101 ×4295, B108 ×25, B404 ×23
- **complejidad**: Función con complejidad ciclomática 45: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · anze3db/django-tui) …[dataclasses], [pruebas] con [pytest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [dataclasses] - [pruebas] con [pytest]  ## Errores comunes encontrados - [uso] de [eval]/[exec]…
- (nota · Andarius/piou) …tui) …[[pytest]].  ## Patrones y técnicas - [CLI] con [argparse] - [[asyncio]] / [[funciones]] [[async]] - [[dataclasses]] - [[pruebas]] con [[pytest]]  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]] ([riesgo] de…
- (nota · browser-use/browser-use) …[pytest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [dataclasses] - logging estructurado - [pruebas] con [pytest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] (riesgo…
