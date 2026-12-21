# cn-vhql/StoryCraft

- Estrellas: 326 · Licencia: MIT · Puntuación: 47.87
- Calidad medida (docs, tipos, tests): 77.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 24 archivos Python y 92 funciones. Patrones detectados: logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 109 avisos (más frecuentes: I001 ×20, UP006 ×19, BLE001 ×18)
- **bandit**: 71 problemas (alta 0, media 0, baja 71); reglas: B101 ×70, B311 ×1
- **radon**: 5 bloques complejos (rango C o peor); la peor: _call_api (src/storycraft/api/image_generator.py) con 15
- **vulture**: 8 elementos sin usar (import ×8)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · ionelmc/pytest-benchmark) …CLI con argparse, [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - CLI con argparse - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con…
- (nota · pytest-dev/pytest-bdd) …CLI con argparse, dataclasses, [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - CLI con argparse - dataclasses - [logging] [estructurado] - [pruebas] con [pytest]…
- (nota · mpetazzoni/sseclient) …[logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - Ninguno detectado…
