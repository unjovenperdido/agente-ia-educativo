# Arcadia-1/virtuoso-bridge-lite

- Estrellas: 1334 · Licencia: MIT · Puntuación: 86.67
- Calidad medida (docs, tipos, tests): 58.6/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 4532 funciones. Patrones detectados: CLI con argparse, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 3 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 7190 problemas (alta 7, media 204, baja 6979); reglas: B101 ×6653, B108 ×183, B603 ×147
- **radon**: 468 bloques complejos (rango C o peor); la peor: _finalize_local_export (src/virtuoso_bridge/virtuoso/layout/streamout.py) con 74
- **vulture**: 13 elementos sin usar (variable ×13)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.32s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 7 problema(s) de severidad alta: 7190 problemas (alta 7, media 204, baja 6979); reglas: B101 ×6653, B108 ×183, B603 ×147
- **complejidad**: Función con complejidad ciclomática 74: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · allure-framework/allure-python) …[pytest]-testmon) …técnicas - [[CLI]] con [[argparse]] - [dataclasses] - [logging] [estructurado] - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]] ([[riesgo]] de…
- (nota · Quchaosheng/workbench-mobile-home-robot) …[unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo]…
- (nota · ariebovenberg/whenever) …[pytest]-testmon) …técnicas - [[CLI]] con [[argparse]] - [dataclasses] - [logging] [estructurado] - [[pruebas]] con [[pytest]] - [[pruebas]] con [[unittest]]  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]] ([[riesgo]] de…
