# apastel/ytmusic-deleter

- Estrellas: 283 · Licencia: GPL-3.0 · Puntuación: 67.16
- Calidad medida (docs, tipos, tests): 56.9/100

## Qué hace y cómo está hecho
Este repositorio tiene 43 archivos Python y 331 funciones. Patrones detectados: CLI con click, cliente HTTP con requests, logging estructurado, pruebas con pytest.

## Patrones y técnicas
- CLI con click
- cliente HTTP con requests
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 718 avisos (más frecuentes: F401 ×289, UP025 ×204, LOG015 ×140)
- **bandit**: 86 problemas (alta 0, media 4, baja 82); reglas: B101 ×71, B110 ×4, B113 ×3
- **radon**: 9 bloques complejos (rango C o peor); la peor: run (gui/src/main/python/main.py) con 41
- **vulture**: 171 elementos sin usar (import ×158, variable ×13)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 41: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · jmathai/elodie) …[CLI] con [click], [cliente] [HTTP] con [requests], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [click] - [cliente] [HTTP] con…
- (nota · juftin/browsr) …[CLI] con [click], asyncio / funciones async, [cliente] [HTTP] con [requests], dataclasses, [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con…
- (nota · peternaame-boop/ytm-player) …[CLI] con [click], asyncio / funciones async, [cliente] [HTTP] con [requests], dataclasses, [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con…
