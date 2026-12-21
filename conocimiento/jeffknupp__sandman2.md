# jeffknupp/sandman2

- Estrellas: 2041 · Licencia: Apache-2.0 · Puntuación: 72.76
- Calidad medida (docs, tipos, tests): 67.7/100

## Qué hace y cómo está hecho
Este repositorio tiene 25 archivos Python y 93 funciones. Patrones detectados: CLI con argparse, pruebas con pytest.

## Patrones y técnicas
- CLI con argparse
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 93 avisos (más frecuentes: F811 ×36, I001 ×16, F401 ×13)
- **bandit**: 82 problemas (alta 1, media 1, baja 80); reglas: B101 ×79, B104 ×1, B105 ×1
- **radon**: 1 bloques complejos (rango C o peor); la peor: _all_resources (sandman2/service.py) con 12
- **vulture**: 3 elementos sin usar (import ×3)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.13s)
- `compileall` → **ok** (0.06s)
- `pytest` → **fail** (0.33s)
- `unittest` → **fail** (0.24s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 82 problemas (alta 1, media 1, baja 80); reglas: B101 ×79, B104 ×1, B105 ×1
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **dependencias**: Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements).
- **pruebas**: Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).

## Recuerdos relacionados (de repos anteriores)
- (nota · syrupy-project/syrupy) …[CLI] con [argparse], dataclasses, [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [argparse] - dataclasses - [pruebas] con [pytest] - [pruebas] con unittest  ## Errores…
- (nota · TheR1D/shell_gpt) …[CLI]] con [argparse], dataclasses, logging estructurado, [[pruebas]] con [[pytest]], [[pruebas]] con [unittest].  ## Patrones y técnicas - [[CLI]] con [argparse] - dataclasses - logging estructurado - [[pruebas]] con [[pytest]…
- (nota · taverntesting/tavern) …[CLI] con [argparse], asyncio / funciones async, cliente HTTP con requests, dataclasses, logging estructurado, [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con…
