# typeddjango/django-stubs

- Estrellas: 1986 · Licencia: MIT · Puntuación: 73.09
- Calidad medida (docs, tipos, tests): 75.2/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 658 funciones. Patrones detectados: asyncio / funciones async, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- asyncio / funciones async
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 12 avisos (más frecuentes: RUF202 ×9, PLW1514 ×2, PT003 ×1)
- **bandit**: 73 problemas (alta 0, media 13, baja 60); reglas: B101 ×60, B308 ×8, B703 ×3
- **radon**: 35 bloques complejos (rango C o peor); la peor: transform_into_proper_attr_type (mypy_django_plugin/transformers/choices.py) con 44
- **vulture**: 67 elementos sin usar (variable ×67)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 44: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · aio-libs/janus) …[asyncio] / [funciones] [async], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados…
- (nota · pytest-dev/pytest-asyncio) …[asyncio] / [funciones] [async], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados…
- (nota · dry-python/returns) …[asyncio] / [funciones] [async], dataclasses, [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - dataclasses - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores…
