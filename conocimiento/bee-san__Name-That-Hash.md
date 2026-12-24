# bee-san/Name-That-Hash

- Estrellas: 1682 · Licencia: GPL-3.0 · Puntuación: 72.44
- Calidad medida (docs, tipos, tests): 49.3/100

## Qué hace y cómo está hecho
Este repositorio tiene 12 archivos Python y 55 funciones. Patrones detectados: CLI con argparse.

## Patrones y técnicas
- CLI con argparse

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 46 avisos (más frecuentes: UP045 ×7, BLE001 ×6, EXE001 ×5)
- **bandit**: 55 problemas (alta 0, media 2, baja 53); reglas: B101 ×21, B105 ×11, B603 ×10
- **radon**: 7 bloques complejos (rango C o peor); la peor: split_statements (scripts/extract_hashcat_tokenizers.py) con 21
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.03s)
- `import_smoke+stub` → **fail** (0.03s)
- `compileall` → **ok** (0.06s)
- `pytest` → **fail** (0.28s)
- `unittest` → **fail** (0.08s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 21: difícil de probar y mantener.
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **dependencias**: Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements).
- **dependencias**: Falta el módulo 'name_that_hash._nth'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.

## Recuerdos relacionados (de repos anteriores)
- (nota · allure-framework/allure-python) …[argparse], pruebas con pytest.  ## Patrones y técnicas - [CLI] con [argparse] - pruebas con pytest  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 3…
- (nota · ariebovenberg/whenever) …y técnicas - [CLI] con [argparse] - pruebas con pytest - pruebas con unittest  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 3 vez/veces…
- (nota · MaxHalford/chime) …3… - (nota · ariebovenberg/whenever) …[[uso]]]] de [[[[eval]]]]/[[[[exec]]]] ([[[[riesgo]]]] de [[[[seguridad]]]]): 1… - (nota · tarpas/[pytest]-testmon) …técnicas - [[[CLI]]] con [[[argparse]]] - dataclasses - logging estructurado - [[pruebas…
