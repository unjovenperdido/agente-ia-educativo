# retentioneering/retentioneering-tools

- Estrellas: 956 · Licencia: Apache-2.0 · Puntuación: 85.52
- Calidad medida (docs, tipos, tests): 66.9/100

## Qué hace y cómo está hecho
Este repositorio tiene 155 archivos Python y 2072 funciones. Patrones detectados: CLI con argparse, dataclasses, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- dataclasses
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 3 vez/veces

## Herramientas de análisis estático
- **ruff**: 508 avisos (más frecuentes: UP006 ×222, BLE001 ×65, UP035 ×60)
- **bandit**: 2057 problemas (alta 2, media 84, baja 1971); reglas: B101 ×1951, B608 ×80, B110 ×10
- **radon**: 89 bloques complejos (rango C o peor); la peor: validate_metric_config (src/retentioneering/metrics/metric_builder.py) con 43
- **vulture**: 17 elementos sin usar (variable ×17)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 2 problema(s) de severidad alta: 2057 problemas (alta 2, media 84, baja 1971); reglas: B101 ×1951, B608 ×80, B110 ×10
- **complejidad**: Función con complejidad ciclomática 43: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · allure-framework/allure-python) …técnicas - [[CLI]] con [[argparse]] - [dataclasses] - logging estructurado - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]] ([[riesgo]] de [[seguridad]]): 1…
- (nota · ariebovenberg/whenever) …técnicas - [[[CLI]]] con [[[argparse]]] - [dataclasses] - logging estructurado - [[[pruebas]]] con [[[pytest]]] - [[[pruebas]]] con [[unittest]]  ## Errores comunes encontrados - [[[uso]]] de [[[eval]]]/[[[exec]]] ([[[riesgo]]] de [[[seguridad]]]): 1…
- (nota · emirmrkaljevic/usb-rea) …[unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]…
