# Quchaosheng/workbench-mobile-home-robot

- Estrellas: 255 · Licencia: Apache-2.0 · Puntuación: 66.85
- Calidad medida (docs, tipos, tests): 75.6/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 2897 funciones. Patrones detectados: CLI con argparse, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 5 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 5695 problemas (alta 0, media 117, baja 5578); reglas: B101 ×5302, B603 ×122, B310 ×68
- **radon**: 464 bloques complejos (rango C o peor); la peor: validate (hardware/motor_driver/tools/validate_motor_driver.py) con 135
- **vulture**: 6 elementos sin usar (variable ×6)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 135: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · allure-framework/allure-python) …[pytest]-testmon) …técnicas - [[CLI]] con [[argparse]] - [dataclasses] - [logging] [estructurado] - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]] ([[riesgo]] de…
- (nota · ariebovenberg/whenever) …[pytest]-testmon) …técnicas - [[CLI]] con [[argparse]] - [dataclasses] - [logging] [estructurado] - [[pruebas]] con [[pytest]] - [[pruebas]] con [[unittest]]  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]] ([[riesgo]] de…
- (nota · anze3db/django-tui) …[pytest]]-testmon) …técnicas - [[[CLI]]] con [[[argparse]]] - [[dataclasses]] - [logging] [estructurado] - [[[pruebas]]] con [[[pytest]]] - [[[pruebas]]] con [unittest]  ## Errores comunes encontrados - [[[uso]]] de [[[eval]]]/[[[exec]]] ([[[riesgo]]] de…
