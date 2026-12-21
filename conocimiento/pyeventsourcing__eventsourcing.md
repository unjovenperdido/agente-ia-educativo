# pyeventsourcing/eventsourcing

- Estrellas: 1694 · Licencia: BSD-3-Clause · Puntuación: 79.9
- Calidad medida (docs, tipos, tests): 75.0/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 1866 funciones. Patrones detectados: CLI con argparse, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- except: sin tipo (oculta errores): 1 vez/veces
- uso de eval/exec (riesgo de seguridad): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 149 avisos (más frecuentes: W291 ×42, ANN001 ×16, E402 ×16)
- **bandit**: 342 problemas (alta 3, media 14, baja 325); reglas: B101 ×279, B105 ×22, B106 ×15
- **radon**: 51 bloques complejos (rango C o peor); la peor: coerce_value (eventsourcing/dataclasses/immutable.py) con 41
- **vulture**: 17 elementos sin usar (import ×14, variable ×3)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.12s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 3 problema(s) de severidad alta: 342 problemas (alta 3, media 14, baja 325); reglas: B101 ×279, B105 ×22, B106 ×15
- **complejidad**: Función con complejidad ciclomática 41: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · mezbaul-h/june) …[estructurado]]].  ## Patrones y técnicas - [[CLI]] con [argparse] - [[asyncio]] / [[funciones]] [[async]] - [cliente] [HTTP] con [requests] - [dataclasses] - [[[logging]]] [[[estructurado]]]  ## [Errores] comunes encontrados - [[[except]]]: [[[sin]]] [[[tipo]]] ([[[oculta]…
- (nota · simonw/csvs-to-sqlite) …[except]]]]: [[[[sin]]]] [[[[tipo]]]] ([[[[oculta]]… - (nota · ScrapeGraphAI/scrapecraft) …requests]]], [[[logging]]] [[[estructurado]]]… - (nota · dosisod/refurb) …técnicas - [asyncio] / [funciones] [async] - [[dataclasses]] - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]…
- (nota · flaggo/pydu) …[logging]]]] [[[[estructurado]]]]… - (nota · dosisod/refurb) …técnicas - asyncio / funciones async - [[[dataclasses]]] - [[[pruebas]]] con [[[pytest]]] - [[[pruebas]]] con [[unittest]]  ## [[[Errores]]] comunes encontrados - [[[[except]]]]: [[[[sin]]]] [[[[tipo]]]] ([[[[oculta]]]] [[[errores…
