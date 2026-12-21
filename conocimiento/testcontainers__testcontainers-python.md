# testcontainers/testcontainers-python

- Estrellas: 2348 · Licencia: Apache-2.0 · Puntuación: 81.03
- Calidad medida (docs, tipos, tests): 69.2/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 879 funciones. Patrones detectados: asyncio / funciones async, cliente HTTP con requests, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- asyncio / funciones async
- cliente HTTP con requests
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- except: sin tipo (oculta errores): 3 vez/veces
- argumento mutable por defecto (def f(x=[])): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 4 avisos (más frecuentes: RUF059 ×1, I001 ×1, RUF100 ×1)
- **bandit**: 1000 problemas (alta 10, media 99, baja 891); reglas: B101 ×812, B106 ×40, B113 ×36
- **radon**: 19 bloques complejos (rango C o peor); la peor: test_get_container_info_structure (tests/core/test_inspect.py) con 37
- **vulture**: 23 elementos sin usar (variable ×23)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 10 problema(s) de severidad alta: 1000 problemas (alta 10, media 99, baja 891); reglas: B101 ×812, B106 ×40, B113 ×36
- **complejidad**: Función con complejidad ciclomática 37: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …CLI con argparse, [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - CLI con…
- (nota · alexpovel/ancv) …nota · [pytest]-dev/[pytest]) …CLI con argparse, [[asyncio]] / [[funciones]] [[async]], [[cliente]] [[HTTP]] con [[requests]], [[dataclasses]], [[logging]] [[estructurado]], [[pruebas]] con [[pytest]], [[pruebas]] con [unittest].  ## Patrones…
- (nota · rushindrasinha/youtube-shorts-pipeline) …CLI con argparse, [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - CLI con…
