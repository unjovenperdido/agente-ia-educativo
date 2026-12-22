# toki-plus/AB-Video-Deduplicator

- Estrellas: 363 · Licencia: MIT · Puntuación: 74.6
- Calidad medida (docs, tipos, tests): 20.0/100

## Qué hace y cómo está hecho
Este repositorio tiene 4 archivos Python y 23 funciones. Patrones detectados: CLI con argparse.

## Patrones y técnicas
- CLI con argparse

## Errores comunes encontrados
- except: sin tipo (oculta errores): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 12 avisos (más frecuentes: BLE001 ×4, I001 ×3, F401 ×1)
- **bandit**: 5 problemas (alta 0, media 0, baja 5); reglas: B603 ×4, B404 ×1
- **radon**: 4 bloques complejos (rango C o peor); la peor: run (src/main.py) con 23
- **vulture**: 1 elementos sin usar (import ×1)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 23: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · kaifcodec/ytconverter) …[CLI] con [argparse].  ## Patrones y técnicas - [CLI] con [argparse]  ## [Errores] comunes encontrados - [except]: [sin] [tipo] ([oculta] [errores]): 3 vez/veces  ## Herramientas de análisis estático…
- (nota · simonw/csvs-to-sqlite) …[CLI]] con [argparse] - [pruebas] con [pytest] - [pruebas] con unittest  ## [[Errores]] comunes encontrados - [[except]]: [[sin]] [[tipo]] ([[oculta]] [[errores]]… - (nota · flaggo/pydu) …[[Errores]]]] comunes encontrados - [[[[[except]…
- (nota · 8go/matrix-commander) …y técnicas - [CLI] con [argparse] - asyncio / funciones async - logging estructurado - pruebas con pytest  ## [Errores] comunes encontrados - [except]: [sin] [tipo] ([oculta] [errores]): 1 vez/veces…
