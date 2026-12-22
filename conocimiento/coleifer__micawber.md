# coleifer/micawber

- Estrellas: 680 · Licencia: MIT · Puntuación: 77.26
- Calidad medida (docs, tipos, tests): 40.0/100

## Qué hace y cómo está hecho
Este repositorio tiene 22 archivos Python y 174 funciones. Patrones detectados: logging estructurado, pruebas con unittest.

## Patrones y técnicas
- logging estructurado
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 112 avisos (más frecuentes: UP031 ×48, F401 ×25, I001 ×14)
- **bandit**: 12 problemas (alta 1, media 8, baja 3); reglas: B403 ×3, B301 ×2, B703 ×2
- **radon**: 1 bloques complejos (rango C o peor); la peor: _resolve (micawber/providers.py) con 15
- **vulture**: 1 elementos sin usar (variable ×1)

## Experimentos (prueba y error)
- `unittest` → **fail** (0.31s)
- `unittest+stub` → **fail** (0.31s)
- `import_smoke` → **ok** (0.19s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 12 problemas (alta 1, media 8, baja 3); reglas: B403 ×3, B301 ×2, B703 ×2
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · graphql-python/graphene-sqlalchemy) …asyncio / funciones async, [logging] [estructurado], [pruebas] con pytest, [pruebas] con [unittest].  ## Patrones y técnicas - asyncio / funciones async - [logging] [estructurado] - [pruebas] con pytest - [pruebas] con…
- (nota · aaugustin/django-sesame) …[logging] [estructurado], [pruebas] con [unittest].  ## Patrones y técnicas - [logging] [estructurado] - [pruebas] con [unittest]  ## Errores comunes encontrados - Ninguno detectado  ## Herramientas de análisis estático - **ruff**: 9…
- (nota · TheKevJames/coveralls-python) …cliente HTTP con requests, dataclasses, [logging] [estructurado], [pruebas] con pytest, [pruebas] con [unittest].  ## Patrones y técnicas - cliente HTTP con requests - dataclasses - [logging] [estructurado] - [pruebas]…
