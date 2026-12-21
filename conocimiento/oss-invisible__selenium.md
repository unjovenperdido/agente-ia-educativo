# oss-invisible/selenium

- Estrellas: 238 · Licencia: MIT · Puntuación: 81.5
- Calidad medida (docs, tipos, tests): 64.2/100

## Qué hace y cómo está hecho
Este repositorio tiene 67 archivos Python y 644 funciones. Patrones detectados: CLI con argparse, pruebas con pytest.

## Patrones y técnicas
- CLI con argparse
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 366 avisos (más frecuentes: UP031 ×115, UP006 ×48, UP045 ×42)
- **bandit**: 376 problemas (alta 0, media 1, baja 375); reglas: B101 ×355, B110 ×12, B603 ×5
- **radon**: 18 bloques complejos (rango C o peor); la peor: result (src/invisible_selenium/_bridge.py) con 22
- **vulture**: 17 elementos sin usar (variable ×16, import ×1)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.02s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 22: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · jlevy/repren) …[CLI] con [argparse], dataclasses, [pruebas] con [pytest].  ## Patrones y técnicas - [CLI] con [argparse] - dataclasses - [pruebas] con [pytest]  ## Errores comunes encontrados - Ninguno detectado  ## Herramientas de…
- (nota · tkarabela/pysubs2) …[CLI] con [argparse], dataclasses, logging estructurado, [pruebas] con [pytest].  ## Patrones y técnicas - [CLI] con [argparse] - dataclasses - logging estructurado - [pruebas] con [pytest]  ## Errores comunes encontrados…
- (nota · py-pdf/pdfly) …[CLI] con [argparse], dataclasses, [pruebas] con [pytest].  ## Patrones y técnicas - [CLI] con [argparse] - dataclasses - [pruebas] con [pytest]  ## Errores comunes encontrados - Ninguno detectado  ## Herramientas de…
