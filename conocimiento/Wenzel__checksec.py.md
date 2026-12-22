# Wenzel/checksec.py

- Estrellas: 355 · Licencia: GPL-3.0 · Puntuación: 65.66
- Calidad medida (docs, tipos, tests): 75.6/100

## Qué hace y cómo está hecho
Este repositorio tiene 11 archivos Python y 75 funciones. Patrones detectados: logging estructurado, pruebas con pytest.

## Patrones y técnicas
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 76 avisos (más frecuentes: LOG015 ×20, UP006 ×10, UP035 ×7)
- **bandit**: 13 problemas (alta 0, media 0, baja 13); reglas: B101 ×8, B404 ×2, B603 ×2
- **radon**: 2 bloques complejos (rango C o peor); la peor: add_checksec_result (checksec/output.py) con 32
- **vulture**: 6 elementos sin usar (variable ×6)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 32: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · tkarabela/pysubs2) …[exito]**: La estrategia 'import_smoke' pasó (fuerza 0.7).  ## Recuerdos relacionados (de repos anteriores) - (nota · ionelmc/[pytest]-benchmark) …[argparse]] - [dataclasses] - [[[logging]]] [[[estructurado]]] - [[[pruebas]]] con…
- (nota · fastapi/typer) …dataclasses, [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - dataclasses - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con unittest  ## Errores comunes encontrados…
- (nota · jasperan/whatsapp-osint) …CLI con argparse, dataclasses, [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - CLI con argparse - dataclasses - [logging] [estructurado] - [pruebas] con [pytest]…
