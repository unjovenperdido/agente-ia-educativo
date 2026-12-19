# simonw/sqlite-utils

- Estrellas: 2292 · Licencia: Apache-2.0 · Puntuación: 88.25
- Calidad medida (docs, tipos, tests): 50.9/100

## Qué hace y cómo está hecho
Este repositorio tiene 70 archivos Python y 1507 funciones. Patrones detectados: CLI con click, dataclasses, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con click
- dataclasses
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 11 vez/veces

## Herramientas de análisis estático
- **ruff**: 82 avisos (más frecuentes: I001 ×51, UP032 ×8, SIM117 ×5)
- **bandit**: 2313 problemas (alta 3, media 53, baja 2257); reglas: B101 ×2243, B608 ×41, B102 ×9
- **radon**: 70 bloques complejos (rango C o peor); la peor: _transform_plan (sqlite_utils/db.py) con 136
- **vulture**: 5 elementos sin usar (variable ×5)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.14s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 3 problema(s) de severidad alta: 2313 problemas (alta 3, media 53, baja 2257); reglas: B101 ×2243, B608 ×41, B102 ×9
- **complejidad**: Función con complejidad ciclomática 136: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · allure-framework/allure-python) …técnicas - [[CLI]] con [argparse] - [dataclasses] - logging estructurado - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]] ([[riesgo]] de [[seguridad]]): 1…
- (nota · ariebovenberg/whenever) …técnicas - [[[CLI]]] con [[argparse]] - [dataclasses] - logging estructurado - [[[pruebas]]] con [[[pytest]]] - [[[pruebas]]] con [[unittest]]  ## Errores comunes encontrados - [[[uso]]] de [[[eval]]]/[[[exec]]] ([[[riesgo]]] de [[[seguridad]]]): 1…
- (nota · dbcli/mycli) …argparse - [CLI] con [click] - [dataclasses] - logging estructurado - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 1…
