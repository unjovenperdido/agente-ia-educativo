# dhondta/python-codext

- Estrellas: 308 · Licencia: GPL-3.0 · Puntuación: 80.91
- Calidad medida (docs, tipos, tests): 47.6/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 1222 funciones. Patrones detectados: CLI con argparse, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- pruebas con unittest

## Errores comunes encontrados
- except: sin tipo (oculta errores): 7 vez/veces
- uso de eval/exec (riesgo de seguridad): 3 vez/veces
- argumento mutable por defecto (def f(x=[])): 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 599 avisos (más frecuentes: I001 ×220, UP031 ×87, BLE001 ×39)
- **bandit**: 78 problemas (alta 14, media 3, baja 61); reglas: B311 ×19, B324 ×14, B112 ×12
- **radon**: 117 bloques complejos (rango C o peor); la peor: _optimal_sequence (src/codext/barcodes/aztec.py) con 77
- **vulture**: 5 elementos sin usar (import ×3, variable ×2)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.02s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 14 problema(s) de severidad alta: 78 problemas (alta 14, media 3, baja 61); reglas: B311 ×19, B324 ×14, B112 ×12
- **complejidad**: Función con complejidad ciclomática 77: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · mherrmann/helium) …[unittest].  ## Patrones y técnicas - [pruebas] con [unittest]  ## [Errores] comunes encontrados - [uso] de [eval]/[exec] (riesgo de seguridad): 2 vez/veces - [except]: [sin] [tipo] ([oculta]…
- (nota · EasternJournalist/utils3d) …[unittest].  ## Patrones y técnicas - [pruebas] con [unittest]  ## [Errores] comunes encontrados - [uso] de [eval]/[exec] (riesgo de seguridad): 1 vez/veces - [except]: [sin] [tipo] ([oculta]…
- (nota · xtekky/TikTok-ViewBot) …cliente HTTP con requests  ## [Errores] comunes encontrados - [except]: [sin] [tipo] ([oculta] [errores]): 9 vez/veces - [uso] de [eval]/[exec] (riesgo de seguridad): 3 vez…
