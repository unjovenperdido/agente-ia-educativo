# kamalfarahani/katharos

- Estrellas: 201 · Licencia: MIT · Puntuación: 73.01
- Calidad medida (docs, tipos, tests): 58.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 95 archivos Python y 1413 funciones. Patrones detectados: CLI con argparse, dataclasses, pruebas con pytest.

## Patrones y técnicas
- CLI con argparse
- dataclasses
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 29 avisos (más frecuentes: I001 ×24, RUF100 ×5)
- **bandit**: 1308 problemas (alta 0, media 0, baja 1308); reglas: B101 ×1298, B311 ×6, B404 ×2
- **radon**: 10 bloques complejos (rango C o peor); la peor: delivery (tests/concurrency/stress/scenarios.py) con 33
- **vulture**: 3 elementos sin usar (variable ×3)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 33: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · jlevy/repren) …[CLI] con [argparse], [dataclasses], [pruebas] con [pytest].  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - [pruebas] con [pytest]  ## Errores comunes encontrados - Ninguno detectado  ## Herramientas de…
- (nota · py-pdf/pdfly) …[CLI] con [argparse], [dataclasses], [pruebas] con [pytest].  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - [pruebas] con [pytest]  ## Errores comunes encontrados - Ninguno detectado  ## Herramientas de…
- (nota · oss-invisible/selenium) …[exito]**: La estrategia 'import_smoke' pasó (fuerza 0.7).  ## Recuerdos relacionados (de repos anteriores) - (nota · jlevy/repren) …[[CLI]] con [[argparse]], [dataclasses], [[pruebas]] con [[pytest]…
