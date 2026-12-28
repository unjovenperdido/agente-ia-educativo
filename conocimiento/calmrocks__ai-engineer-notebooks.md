# calmrocks/ai-engineer-notebooks

- Estrellas: 802 · Licencia: MIT · Puntuación: 85.26
- Calidad medida (docs, tipos, tests): 48.9/100

## Qué hace y cómo está hecho
Este repositorio tiene 28 archivos Python y 166 funciones. Patrones detectados: asyncio / funciones async, pruebas con unittest.

## Patrones y técnicas
- asyncio / funciones async
- pruebas con unittest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 286 avisos (más frecuentes: I001 ×92, SIM115 ×92, BLE001 ×21)
- **bandit**: 15 problemas (alta 4, media 8, baja 3); reglas: B310 ×5, B324 ×4, B101 ×3
- **radon**: 29 bloques complejos (rango C o peor); la peor: check_platform (12-case-studies-and-capstone/04-deepfake-detection/02-golden-set/qa.py) con 39
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.07s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 4 problema(s) de severidad alta: 15 problemas (alta 4, media 8, baja 3); reglas: B310 ×5, B324 ×4, B101 ×3
- **complejidad**: Función con complejidad ciclomática 39: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · BrianPugh/cyclopts) …[pruebas] con [unittest].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - dataclasses - [pruebas] con pytest - [pruebas] con [unittest]  ## Errores comunes encontrados - [argumento] [mutable] por [defecto] ([def]…
- (nota · holoviz/param) …[unittest].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - logging estructurado - [pruebas] con pytest - [pruebas] con [unittest]  ## Errores comunes encontrados - [argumento] [mutable] por [defecto] ([def] f…
- (nota · gidgethub/gidgethub) …[pruebas] con [unittest].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - [pruebas] con pytest - [pruebas] con [unittest]  ## Errores comunes encontrados - [argumento] [mutable] por [defecto] ([def] f…
