# kaifcodec/ytconverter

- Estrellas: 693 · Licencia: MIT · Puntuación: 68.79
- Calidad medida (docs, tipos, tests): 29.1/100

## Qué hace y cómo está hecho
Este repositorio tiene 25 archivos Python y 33 funciones. Patrones detectados: CLI con argparse.

## Patrones y técnicas
- CLI con argparse

## Errores comunes encontrados
- except: sin tipo (oculta errores): 3 vez/veces

## Herramientas de análisis estático
- **ruff**: 99 avisos (más frecuentes: F401 ×32, BLE001 ×28, PLR1722 ×10)
- **bandit**: 63 problemas (alta 0, media 0, baja 63); reglas: B603 ×24, B607 ×19, B404 ×10
- **radon**: 7 bloques complejos (rango C o peor); la peor: run (ytconverter/downloaders/single_mp4.py) con 29
- **vulture**: 5 elementos sin usar (import ×5)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 29: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · simonw/csvs-to-sqlite) …[CLI]] con [argparse] - [pruebas] con [pytest] - [pruebas] con unittest  ## [[Errores]] comunes encontrados - [[except]]: [[sin]] [[tipo]] ([[oculta]] [[errores]]… - (nota · flaggo/pydu) …[[Errores]]]] comunes encontrados - [[[[[except]…
- (nota · 8go/matrix-commander) …y técnicas - [CLI] con [argparse] - asyncio / funciones async - logging estructurado - pruebas con pytest  ## [Errores] comunes encontrados - [except]: [sin] [tipo] ([oculta] [errores]): 1 vez/veces…
- (nota · sdaqo/anipy-cli) …Patrones y técnicas - [CLI] con [argparse] - cliente HTTP con requests - dataclasses - logging estructurado  ## [Errores] comunes encontrados - [except]: [sin] [tipo] ([oculta] [errores]): 4 vez/veces…
