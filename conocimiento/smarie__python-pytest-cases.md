# smarie/python-pytest-cases

- Estrellas: 377 · Licencia: BSD-3-Clause · Puntuación: 62.97
- Calidad medida (docs, tipos, tests): 44.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 974 funciones. Patrones detectados: CLI con click, asyncio / funciones async, logging estructurado, pruebas con pytest.

## Patrones y técnicas
- CLI con click
- asyncio / funciones async
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 1 vez/veces
- uso de eval/exec (riesgo de seguridad): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 673 avisos (más frecuentes: UP031 ×213, I001 ×148, RUF100 ×66)
- **bandit**: 625 problemas (alta 0, media 1, baja 624); reglas: B101 ×617, B110 ×4, B311 ×3
- **radon**: 26 bloques complejos (rango C o peor); la peor: _process_argvalues (src/pytest_cases/fixture_parametrize_plus.py) con 57
- **vulture**: 94 elementos sin usar (variable ×93, import ×1)

## Experimentos (prueba y error)
- `unittest` → **fail** (1.3s)
- `import_smoke` → **ok** (0.15s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 57: difícil de probar y mantener.
- **pruebas**: Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · absadiki/subsai) …gTTS) …[[CLI]] con [click] - cliente HTTP con requests - [[logging]] [[estructurado]] - [[pruebas]] con [pytest] - [[pruebas]] con [unittest]  ## Errores comunes encontrados - [[argumento]] [[mutable]] por [[defecto]] ([def…
- (nota · vitalik/django-ninja) …flytekit) …con [click] - [[asyncio]] / [[funciones]] [[async]] - [dataclasses] - [[logging]] [[estructurado]] - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## Errores comunes encontrados - [[argumento]] [[mutable]] por [[defecto]] (def f…
- (nota · gidgethub/gidgethub) …[asyncio]] / [[funciones]] [[async]] - dataclasses - [logging] [estructurado] - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## Errores comunes encontrados - [[argumento]] [[mutable]] por [[defecto]] ([def]… - (nota · absadiki/subsai) …[[pruebas]…
