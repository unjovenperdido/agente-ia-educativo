# 15r10nk/inline-snapshot

- Estrellas: 760 · Licencia: MIT · Puntuación: 77.67
- Calidad medida (docs, tipos, tests): 52.0/100

## Qué hace y cómo está hecho
Este repositorio tiene 164 archivos Python y 1040 funciones. Patrones detectados: CLI con argparse, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 10 vez/veces
- uso de eval/exec (riesgo de seguridad): 9 vez/veces
- except: sin tipo (oculta errores): 3 vez/veces

## Herramientas de análisis estático
- **ruff**: 336 avisos (más frecuentes: I001 ×102, UP035 ×58, UP006 ×32)
- **bandit**: 316 problemas (alta 1, media 11, baja 304); reglas: B101 ×289, B307 ×6, B404 ×5
- **radon**: 35 bloques complejos (rango C o peor); la peor: apply_all (src/inline_snapshot/_core/_change.py) con 40
- **vulture**: 11 elementos sin usar (variable ×11)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.38s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 316 problemas (alta 1, media 11, baja 304); reglas: B101 ×289, B307 ×6, B404 ×5
- **complejidad**: Función con complejidad ciclomática 40: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · absadiki/subsai) …[logging] [estructurado], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [logging] [estructurado] - [pruebas] con [unittest]  ## Errores comunes encontrados - [argumento] [mutable] por [defecto] ([def]…
- (nota · ideoforms/isobar) …[estructurado], [pruebas] con [pytest].  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest]  ## Errores comunes encontrados - [argumento] [mutable] por [defecto] ([def]…
- (nota · vitalik/django-ninja) …[unittest].  ## Patrones y técnicas - asyncio / funciones async - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [argumento] [mutable] por [defecto] ([def]…
