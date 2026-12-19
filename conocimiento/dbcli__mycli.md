# dbcli/mycli

- Estrellas: 12013 · Licencia: BSD-3-Clause · Puntuación: 86.06
- Calidad medida (docs, tipos, tests): 66.2/100

## Qué hace y cómo está hecho
Este repositorio tiene 167 archivos Python y 4024 funciones. Patrones detectados: CLI con argparse, CLI con click, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- CLI con click
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 4646 problemas (alta 1, media 103, baja 4542); reglas: B101 ×4407, B108 ×76, B105 ×58
- **radon**: 111 bloques complejos (rango C o peor); la peor: run_from_cli_args (mycli/cli_runner.py) con 180
- **vulture**: 60 elementos sin usar (variable ×60)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.06s)
- `unittest` → **fail** (0.08s)
- `compileall` → **ok** (0.43s)
- `pytest` → **fail** (0.4s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 4646 problemas (alta 1, media 103, baja 4542); reglas: B101 ×4407, B108 ×76, B105 ×58
- **complejidad**: Función con complejidad ciclomática 180: difícil de probar y mantener.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **pruebas**: Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.

## Recuerdos relacionados (de repos anteriores)
- (nota · allure-framework/allure-python) …[CLI]] con [[argparse]]… - (nota · [pytest]-dev/[pytest]) …requests - [dataclasses] - [logging] [estructurado] - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]…
- (nota · tarpas/pytest-testmon) …[unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] (riesgo…
- (nota · ariebovenberg/whenever) …tarpas/[pytest]-testmon) …técnicas - [[CLI]] con [[argparse]] - [dataclasses] - [logging] [estructurado] - [[pruebas]] con [[pytest]] - [[pruebas]] con [[unittest]]  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]] ([riesgo…
