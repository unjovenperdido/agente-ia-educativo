# dagoSte/squadra

- Estrellas: 1052 · Licencia: MIT · Puntuación: 78.65
- Calidad medida (docs, tipos, tests): 40.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 2728 funciones. Patrones detectados: CLI con argparse, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 1502 avisos (más frecuentes: I001 ×491, PLW1510 ×162, F401 ×129)
- **bandit**: 631 problemas (alta 3, media 75, baja 553); reglas: B603 ×263, B404 ×170, B607 ×85
- **radon**: 605 bloques complejos (rango C o peor); la peor: dispatch (scripts/squadra.py) con 375
- **vulture**: 13 elementos sin usar (import ×7, variable ×6)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 3 problema(s) de severidad alta: 631 problemas (alta 3, media 75, baja 553); reglas: B603 ×263, B404 ×170, B607 ×85
- **complejidad**: Función con complejidad ciclomática 375: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · allure-framework/allure-python) …técnicas - [[CLI]] con [[argparse]] - dataclasses - logging estructurado - [[pruebas]] con [pytest] - [[pruebas]] con [unittest]  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]] ([[riesgo]] de [[seguridad]]): 1…
- (nota · ariebovenberg/whenever) …[unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [pruebas] con pytest - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 3…
- (nota · emirmrkaljevic/usb-rea) …[unittest].  ## Patrones y técnicas - [CLI] con [argparse] - dataclasses - [pruebas] con pytest - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]…
