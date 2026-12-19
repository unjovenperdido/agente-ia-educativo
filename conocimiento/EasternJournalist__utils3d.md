# EasternJournalist/utils3d

- Estrellas: 298 · Licencia: MIT · Puntuación: 80.81
- Calidad medida (docs, tipos, tests): 74.7/100

## Qué hace y cómo está hecho
Este repositorio tiene 55 archivos Python y 609 funciones. Patrones detectados: pruebas con unittest.

## Patrones y técnicas
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 1 vez/veces
- except: sin tipo (oculta errores): 5 vez/veces

## Herramientas de análisis estático
- **ruff**: 1668 avisos (más frecuentes: B018 ×474, F822 ×302, PYI048 ×283)
- **bandit**: 161 problemas (alta 0, media 1, baja 160); reglas: B101 ×155, B110 ×5, B102 ×1
- **radon**: 40 bloques complejos (rango C o peor); la peor: read_obj (utils3d/numpy/io/obj.py) con 91
- **vulture**: 18 elementos sin usar (import ×15, variable ×3)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.05s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 91: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · seleniumbase/SeleniumBase) …cliente] [HTTP] con [requests] - dataclasses - [logging] [estructurado]  ## [Errores] comunes encontrados - [except]: [sin] [tipo] ([oculta] [errores]): 36 vez/veces - [[uso]] de [[eval]]/[[exec]] ([[riesgo]] de… 
- (nota · allure-framework/allure-python) …1… - (nota · seleniumbase/SeleniumBase) …[[pruebas]]] con [[pytest]] - [[[pruebas]]] con [unittest]  ## [Errores] comunes encontrados - [[[uso]]] de [[[eval]]]/[[[exec]]] ([[[riesgo]]] de [[[seguridad]]]): 22… - (nota · aaravshah1311/Agent…
- (nota · ariebovenberg/whenever) …[unittest].  ## Patrones y técnicas - CLI con argparse - [pruebas] con pytest - [pruebas] con [unittest]  ## [Errores] comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 3…
