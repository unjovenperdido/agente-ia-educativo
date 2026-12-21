# antoniorodr/memo

- Estrellas: 375 · Licencia: Apache-2.0 · Puntuación: 81.31
- Calidad medida (docs, tipos, tests): 51.6/100

## Qué hace y cómo está hecho
Este repositorio tiene 14 archivos Python y 44 funciones. Patrones detectados: CLI con click, pruebas con pytest.

## Patrones y técnicas
- CLI con click
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 28 avisos (más frecuentes: PLW1510 ×19, I001 ×5, DTZ002 ×2)
- **bandit**: 49 problemas (alta 1, media 0, baja 48); reglas: B603 ×19, B607 ×17, B101 ×9
- **radon**: 1 bloques complejos (rango C o peor); la peor: notes (src/memo/memo.py) con 27
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `unittest` → **sin_pruebas** (0.04s)
- `compileall` → **ok** (0.04s)
- `import_smoke` → **ok** (0.02s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 49 problemas (alta 1, media 0, baja 48); reglas: B603 ×19, B607 ×17, B101 ×9
- **complejidad**: Función con complejidad ciclomática 27: difícil de probar y mantener.
- **sin_pruebas**: El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · level09/enferno) …[CLI] con [click], asyncio / funciones async, logging estructurado, [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [click] - asyncio / funciones async - logging…
- (nota · pallets/click) …[CLI] con [click], dataclasses, logging estructurado, [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [click] - dataclasses - logging estructurado - [pruebas] con [pytest]…
- (nota · wistbean/learn_python3_spider) …05s) - `compileall` → **fail** (3.75s) - `[pytest]` → **[sin_pruebas]** (0.25s) - `unittest` → **[sin_pruebas]** (0.05s)  ## Qué aprendí - **[seguridad_codigo]**: bandit encontró 81 problema(s…
