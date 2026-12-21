# antonagestam/phantom-types

- Estrellas: 238 · Licencia: BSD-3-Clause · Puntuación: 73.93
- Calidad medida (docs, tipos, tests): 63.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 60 archivos Python y 503 funciones. Patrones detectados: dataclasses, pruebas con pytest.

## Patrones y técnicas
- dataclasses
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 316 problemas (alta 0, media 0, baja 316); reglas: B101 ×316
- **radon**: 4 bloques complejos (rango C o peor); la peor: is_subtype (src/phantom/_utils/misc.py) con 32
- **vulture**: 160 elementos sin usar (variable ×160)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 32: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · tkarabela/pysubs2) …[exito]**: La estrategia 'import_smoke' pasó (fuerza 0.7).  ## Recuerdos relacionados (de repos anteriores) - (nota · ionelmc/[pytest]-benchmark) …[argparse]] - [[dataclasses]] - [[logging]] [[estructurado]] - [[[pruebas]]] con…
- (nota · fastapi/typer) …[dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [dataclasses] - logging estructurado - [pruebas] con [pytest] - [pruebas] con unittest  ## Errores comunes encontrados…
- (nota · jasperan/whatsapp-osint) …CLI con argparse, [dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - CLI con argparse - [dataclasses] - logging estructurado - [pruebas] con [pytest]…
