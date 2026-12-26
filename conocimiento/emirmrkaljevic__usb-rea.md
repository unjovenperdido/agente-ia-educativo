# emirmrkaljevic/usb-rea

- Estrellas: 1709 · Licencia: MIT · Puntuación: 87.63
- Calidad medida (docs, tipos, tests): 56.0/100

## Qué hace y cómo está hecho
Este repositorio tiene 94 archivos Python y 1104 funciones. Patrones detectados: CLI con argparse, dataclasses, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- dataclasses
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 4 vez/veces

## Herramientas de análisis estático
- **ruff**: 195 avisos (más frecuentes: I001 ×74, RUF007 ×27, B023 ×20)
- **bandit**: 1904 problemas (alta 0, media 6, baja 1898); reglas: B101 ×1871, B311 ×14, B603 ×6
- **radon**: 181 bloques complejos (rango C o peor); la peor: _infer_command (src/usb_rea/infer.py) con 237
- **vulture**: 4 elementos sin usar (variable ×4)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 237: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · allure-framework/allure-python) …técnicas - [[CLI]] con [[argparse]] - [dataclasses] - logging estructurado - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]] ([[riesgo]] de [[seguridad]]): 1…
- (nota · ariebovenberg/whenever) …técnicas - [[[CLI]]] con [[[argparse]]] - [dataclasses] - logging estructurado - [[[pruebas]]] con [[[pytest]]] - [[[pruebas]]] con [[unittest]]  ## Errores comunes encontrados - [[[uso]]] de [[[eval]]]/[[[exec]]] ([[[riesgo]]] de [[[seguridad]]]): 1…
- (nota · Quchaosheng/workbench-mobile-home-robot) …técnicas - [CLI] con [argparse] - [dataclasses] - logging estructurado - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 5…
