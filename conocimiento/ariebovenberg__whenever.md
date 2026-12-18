# ariebovenberg/whenever

- Estrellas: 2420 · Licencia: MIT · Puntuación: 81.19
- Calidad medida (docs, tipos, tests): 58.2/100

## Qué hace y cómo está hecho
Este repositorio tiene 68 archivos Python y 2785 funciones. Patrones detectados: CLI con argparse, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 3 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 2864 problemas (alta 0, media 13, baja 2851); reglas: B101 ×2823, B603 ×13, B301 ×10
- **radon**: 97 bloques complejos (rango C o peor); la peor: __eq__ (pysrc/whenever/_ideltas.py) con 41
- **vulture**: 11 elementos sin usar (variable ×11)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 41: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · allure-framework/allure-python) …técnicas - [[CLI]] con [[argparse]] - dataclasses - logging estructurado - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]] ([[riesgo]] de [[seguridad]]): 1…
- (nota · tarpas/pytest-testmon) …técnicas - [CLI] con [argparse] - dataclasses - logging estructurado - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 1…
- (nota · strawberry-graphql/strawberry) …[pytest]]-dev/[[pytest]]) …requests - [dataclasses] - [logging] [estructurado] - [[[pruebas]]] con [[[pytest]]] - [[[pruebas]]] con [unittest]  ## Errores comunes encontrados - [[[uso]]] de [[[eval]]]/[[[exec]]] ([[[riesgo]]] de [[seguridad]… - (nota…
