# kellyjonbrazil/jello

- Estrellas: 536 · Licencia: MIT · Puntuación: 83.15
- Calidad medida (docs, tipos, tests): 63.1/100

## Qué hace y cómo está hecho
Este repositorio tiene 15 archivos Python y 395 funciones. Patrones detectados: pruebas con unittest.

## Patrones y técnicas
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 3 vez/veces

## Herramientas de análisis estático
- **ruff**: 57 avisos (más frecuentes: I001 ×10, BLE001 ×8, EXE001 ×7)
- **bandit**: 14 problemas (alta 0, media 5, baja 9); reglas: B404 ×3, B603 ×3, B102 ×2
- **radon**: 9 bloques complejos (rango C o peor); la peor: main (jello/cli.py) con 49
- **vulture**: 5 elementos sin usar (variable ×5)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 49: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · allure-framework/allure-python) …1… - (nota · seleniumbase/SeleniumBase) …[[pruebas]]] con [[pytest]] - [[[pruebas]]] con [unittest]  ## Errores comunes encontrados - [[[uso]]] de [[[eval]]]/[[[exec]]] ([[[riesgo]]] de [[[seguridad]]]): 22… - (nota · aaravshah1311/Agent…
- (nota · python-attrs/attrs) …22… - (nota · aaravshah1311/Agent… - (nota · ariebovenberg/whenever) …[[pruebas]]] con [[pytest]] - [[[pruebas]]] con [[[unittest]]]  ## Errores comunes encontrados - [[[uso]]] de [[[eval]]]/[[[exec]]] ([[[riesgo]]] de [[[seguridad]]]): 1…
- (nota · ariebovenberg/whenever) …[unittest].  ## Patrones y técnicas - CLI con argparse - [pruebas] con pytest - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 3…
