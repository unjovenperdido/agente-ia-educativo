# learnbyexample/TUI-apps

- Estrellas: 1027 · Licencia: MIT · Puntuación: 49.23
- Calidad medida (docs, tipos, tests): 22.9/100

## Qué hace y cómo está hecho
Este repositorio tiene 37 archivos Python y 248 funciones. Patrones detectados: ninguno destacable.

## Patrones y técnicas
- (ninguno detectado)

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 14 vez/veces
- archivo con error de sintaxis: 24 vez/veces

## Herramientas de análisis estático
- **ruff**: 98 avisos (más frecuentes: invalid-syntax ×25, I001 ×15, RUF012 ×11)
- **bandit**: 159 problemas (alta 6, media 14, baja 139); reglas: B101 ×123, B311 ×10, B307 ×8
- **radon**: 3 bloques complejos (rango C o peor); la peor: generate_winning_moves (ConnectSquare/connect_square.py) con 32
- **vulture**: 9 elementos sin usar (variable ×7, import ×2)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.02s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 6 problema(s) de severidad alta: 159 problemas (alta 6, media 14, baja 139); reglas: B101 ×123, B311 ×10, B307 ×8
- **complejidad**: Función con complejidad ciclomática 32: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · allure-framework/allure-python) …encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 3 vez/veces  ## Experimentos (prueba y [error]) - `import_smoke` → **ok** (0.03s)  ## Qué aprendí - **[exito]**: La…
- (nota · meejah/txtorcon) …funciones async - pruebas con unittest  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 1 vez/veces - argumento mutable por defecto (def f…
- (nota · ariebovenberg/whenever) …con pytest - pruebas con unittest  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 3 vez/veces  ## Herramientas de análisis estático - **ruff**: 0…
