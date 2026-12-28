# ZacharyHampton/HomeHarvest

- Estrellas: 781 · Licencia: MIT · Puntuación: 75.42
- Calidad medida (docs, tipos, tests): 63.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 17 archivos Python y 276 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, cliente HTTP con requests, logging estructurado, pruebas con pytest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- cliente HTTP con requests
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 160 avisos (más frecuentes: RUF013 ×25, F401 ×21, I001 ×19)
- **bandit**: 285 problemas (alta 0, media 0, baja 285); reglas: B101 ×281, B110 ×2, B311 ×2
- **radon**: 33 bloques complejos (rango C o peor); la peor: general_search (homeharvest/core/scrapers/realtor/__init__.py) con 75
- **vulture**: 1 elementos sin usar (import ×1)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.27s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 75: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], dataclasses, [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con…
- (nota · Auriti-Labs/geo-optimizer-skill) …[CLI] con [argparse], [CLI] con click, [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], dataclasses, [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y…
- (nota · rushindrasinha/youtube-shorts-pipeline) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], dataclasses, [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con…
