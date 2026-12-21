# CXRunfree/Autovisor

- Estrellas: 1341 · Licencia: MIT · Puntuación: 73.43
- Calidad medida (docs, tipos, tests): 50.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 35 archivos Python y 320 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, cliente HTTP con requests, dataclasses, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- cliente HTTP con requests
- dataclasses
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 90 avisos (más frecuentes: G010 ×26, I001 ×20, BLE001 ×20)
- **bandit**: 14 problemas (alta 0, media 3, baja 11); reglas: B113 ×3, B311 ×3, B605 ×2
- **radon**: 12 bloques complejos (rango C o peor); la peor: learn_lesson (modules/course_playback.py) con 29
- **vulture**: 3 elementos sin usar (variable ×2, import ×1)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.51s)
- `import_smoke+stub` → **fail** (0.47s)
- `compileall` → **ok** (0.09s)
- `pytest` → **ok** (0.79s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 29: difícil de probar y mantener.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **exito**: La estrategia 'pytest' pasó (fuerza 1.0).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], logging estructurado, [pruebas] con pytest, [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
- (nota · rushindrasinha/youtube-shorts-pipeline) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], logging estructurado, [pruebas] con pytest, [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
- (nota · assertpy/assertpy) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], logging estructurado, [pruebas] con pytest, [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
