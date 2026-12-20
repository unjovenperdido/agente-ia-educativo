# simonw/csvs-to-sqlite

- Estrellas: 938 · Licencia: Apache-2.0 · Puntuación: 60.05
- Calidad medida (docs, tipos, tests): 43.8/100

## Qué hace y cómo está hecho
Este repositorio tiene 6 archivos Python y 48 funciones. Patrones detectados: CLI con click, pruebas con pytest.

## Patrones y técnicas
- CLI con click
- pruebas con pytest

## Errores comunes encontrados
- except: sin tipo (oculta errores): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 78 avisos (más frecuentes: UP032 ×32, SIM115 ×21, SIM905 ×8)
- **bandit**: 82 problemas (alta 1, media 7, baja 74); reglas: B101 ×74, B608 ×7, B324 ×1
- **radon**: 4 bloques complejos (rango C o peor); la peor: cli (csvs_to_sqlite/cli.py) con 35
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 82 problemas (alta 1, media 7, baja 74); reglas: B101 ×74, B608 ×7, B324 ×1
- **complejidad**: Función con complejidad ciclomática 35: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · nbQA-dev/nbQA) …[pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con argparse - [pruebas] con [pytest] - [pruebas] con unittest  ## [Errores] comunes encontrados - [except]: [sin] [tipo] ([oculta] [errores]…
- (nota · flaggo/pydu) …[Errores]]] comunes encontrados - [[[[except]]]]: [[[[sin]]]] [[[[tipo]]]] ([[[[oculta]]]…  - (nota · nbQA-dev/nbQA) …[[pruebas]]] con [[[pytest]]] - [[[pruebas]]] con [[unittest]]  ## [[[Errores]]] comunes encontrados - [[[except]]]: [[[sin]]] [[[tipo]]] ([[[oculta]…
- (nota · ScrapeGraphAI/scrapecraft) …requests]]], [[logging]] [[estructurado]]… - (nota · dosisod/refurb) …técnicas - [asyncio] / [funciones] [async] - [dataclasses] - [pruebas] con [pytest] - [pruebas] con unittest  ## [[Errores]] comunes encontrados - [[[except]]]: [[[sin]]] [[[tipo]]] ([[[oculta]]… 
