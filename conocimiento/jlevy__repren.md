# jlevy/repren

- Estrellas: 375 · Licencia: MIT · Puntuación: 70.0
- Calidad medida (docs, tipos, tests): 51.7/100

## Qué hace y cómo está hecho
Este repositorio tiene 7 archivos Python y 140 funciones. Patrones detectados: CLI con argparse, dataclasses, pruebas con pytest.

## Patrones y técnicas
- CLI con argparse
- dataclasses
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 238 problemas (alta 0, media 4, baja 234); reglas: B101 ×193, B603 ×20, B607 ×19
- **radon**: 6 bloques complejos (rango C o peor); la peor: _run_cli (repren/repren.py) con 54
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.07s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 54: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · py-pdf/pdfly) …[CLI] con [argparse], [dataclasses], [pruebas] con [pytest].  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - [pruebas] con [pytest]  ## Errores comunes encontrados - Ninguno detectado  ## Herramientas de…
- (nota · tkarabela/pysubs2) …[CLI] con [argparse], [dataclasses], logging estructurado, [pruebas] con [pytest].  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - logging estructurado - [pruebas] con [pytest]  ## Errores comunes encontrados…
- (nota · jasperan/whatsapp-osint) …[CLI] con [argparse], [dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - logging estructurado - [pruebas] con [pytest]…
