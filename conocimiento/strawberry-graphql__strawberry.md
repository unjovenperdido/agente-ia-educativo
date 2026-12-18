# strawberry-graphql/strawberry

- Estrellas: 4734 · Licencia: MIT · Puntuación: 83.23
- Calidad medida (docs, tipos, tests): 73.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 1470 funciones. Patrones detectados: asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest.

## Patrones y técnicas
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: no disponible (salida no interpretable (JSONDecodeError))
- **radon**: 131 bloques complejos (rango C o peor); la peor: _get_namespace_from_ast (strawberry/utils/typing.py) con 43
- **vulture**: 50 elementos sin usar (variable ×44, import ×6)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.05s)
- `import_smoke+stub` → **fail** (0.05s)
- `import_smoke+stub` → **fail** (0.05s)
- `compileall` → **ok** (0.76s)
- `pytest` → **fail** (0.25s)
- `unittest` → **fail** (0.49s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 43: difícil de probar y mantener.
- **correccion**: Se creó un stub para 'typing_extensions' y se reintentó: resultado fail.
- **correccion**: Se creó un stub para 'nox' y se reintentó: resultado fail.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **pruebas**: Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).

## Recuerdos relacionados (de repos anteriores)
- (nota · tarpas/pytest-testmon) …[uso]]] de [[[eval]]]/[[[exec]]] ([[[riesgo]]… - (nota · [pytest]-dev/[pytest]) …[argparse] - [asyncio] / [funciones] [async] - cliente HTTP con requests - [[dataclasses]] - [[logging]] [[estructurado]] - [[pruebas]] con [[pytest]] - [[pruebas]…
- (nota · allure-framework/allure-python) …nota · [pytest]-dev/[pytest]) …requests - [dataclasses] - [logging] [estructurado] - [[pruebas]] con [[pytest]] - [[pruebas]] con unittest  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]] ([[riesgo]] de [seguridad…
- (nota · pytest-dev/pytest) …[asyncio] / [funciones] [async] - cliente HTTP con requests - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con unittest  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo]…
