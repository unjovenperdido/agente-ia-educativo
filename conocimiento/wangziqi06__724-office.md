# wangziqi06/724-office

- Estrellas: 1019 · Licencia: MIT · Puntuación: 84.82
- Calidad medida (docs, tipos, tests): 36.8/100

## Qué hace y cómo está hecho
Este repositorio tiene 16 archivos Python y 236 funciones. Patrones detectados: logging estructurado.

## Patrones y técnicas
- logging estructurado

## Errores comunes encontrados
- archivo con error de sintaxis: 2 vez/veces
- uso de eval/exec (riesgo de seguridad): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 530 avisos (más frecuentes: UP031 ×250, BLE001 ×124, S110 ×32)
- **bandit**: 122 problemas (alta 2, media 37, baja 83); reglas: B110 ×32, B310 ×26, B603 ×23
- **radon**: 41 bloques complejos (rango C o peor); la peor: handle_callback (xiaowang.py) con 60
- **vulture**: 2 elementos sin usar (import ×2)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.17s)
- `import_smoke+stub` → **fail** (0.17s)
- `compileall` → **fail** (0.12s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 2 problema(s) de severidad alta: 122 problemas (alta 2, media 37, baja 83); reglas: B110 ×32, B310 ×26, B603 ×23
- **complejidad**: Función con complejidad ciclomática 60: difícil de probar y mantener.
- **sintaxis**: Error de sintaxis: posible versión de Python distinta a la que espera el repo.
- **sintaxis**: Error de sintaxis: posible versión de Python distinta a la que espera el repo.

## Recuerdos relacionados (de repos anteriores)
- (nota · learnbyexample/TUI-apps) …detectado)  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 14 vez/veces - [archivo] con [error] de [sintaxis]: 24 vez/veces  ## Herramientas de…
- (nota · EventRegistry/event-registry-python) …[logging] [estructurado] - pruebas con unittest  ## Errores comunes encontrados - [archivo] con [error] de [sintaxis]: 14 vez/veces - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 1…
- (nota · allure-framework/allure-python) …con [argparse] - dataclasses - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con unittest  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]] ([[riesgo]] de [[seguridad]]): 1… - (nota · seleniumbase…
