# ecoron/SerpScrap

- Estrellas: 273 · Licencia: MIT · Puntuación: 66.47
- Calidad medida (docs, tipos, tests): 60.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 88 archivos Python y 776 funciones. Patrones detectados: CLI con click, dataclasses, logging estructurado, pruebas con pytest.

## Patrones y técnicas
- CLI con click
- dataclasses
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: no disponible (salió con código 101: sage: "Resource temporarily unavailable" }
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace)
- **bandit**: 741 problemas (alta 0, media 20, baja 721); reglas: B101 ×713, B310 ×11, B108 ×4
- **radon**: 70 bloques complejos (rango C o peor); la peor: ValidatorConfig (scrapcore/validator_config.py) con 90
- **vulture**: 1 elementos sin usar (variable ×1)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (1.32s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 90: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · seapagan/fastapi-template) …[CLI] con [click], asyncio / funciones async, [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [click] - asyncio / funciones async…
- (nota · lucafaggianelli/plombery) …[CLI] con [click], asyncio / funciones async, [dataclasses], [logging] [estructurado], [pruebas] con [pytest].  ## Patrones y técnicas - [CLI] con [click] - asyncio / funciones async - [dataclasses] - [logging] [estructurado]…
- (nota · mbarkhau/bumpver) …[click]) …[[CLI]] con [[click]], [dataclasses], [[logging]] [[estructurado]], [[pruebas]] con [[pytest]], [[pruebas]] con unittest.  ## Patrones y técnicas - [[CLI]] con [[click]] - [dataclasses] - [[logging]] [[estructurado]] - [[pruebas]] con…
