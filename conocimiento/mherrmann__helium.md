# mherrmann/helium

- Estrellas: 8341 · Licencia: MIT · Puntuación: 83.65
- Calidad medida (docs, tipos, tests): 42.0/100

## Qué hace y cómo está hecho
Este repositorio tiene 56 archivos Python y 830 funciones. Patrones detectados: pruebas con unittest.

## Patrones y técnicas
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 2 vez/veces
- except: sin tipo (oculta errores): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 122 avisos (más frecuentes: I001 ×47, UP008 ×37, UP031 ×22)
- **bandit**: 9 problemas (alta 0, media 2, baja 7); reglas: B101 ×4, B307 ×2, B404 ×1
- **radon**: 1 bloques complejos (rango C o peor); la peor: repr_args (helium/_impl/util/inspect_.py) con 15
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.29s)

## Qué aprendí
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · EasternJournalist/utils3d) …[unittest].  ## Patrones y técnicas - [pruebas] con [unittest]  ## [Errores] comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]): 1 vez/veces - [except]: [sin] [tipo] ([oculta]…
- (nota · allure-framework/allure-python) …1… - (nota · seleniumbase/SeleniumBase) …[[pruebas]]] con [[pytest]] - [[[pruebas]]] con [unittest]  ## [Errores] comunes encontrados - [[[uso]]] de [[[eval]]]/[[[exec]]] ([[[riesgo]]] de [[[seguridad]]]): 22… - (nota · aaravshah1311/Agent…
- (nota · seleniumbase/SeleniumBase) …cliente] [HTTP] con [requests] - dataclasses - [logging] [estructurado]  ## [Errores] comunes encontrados - [except]: [sin] [tipo] ([oculta] [errores]): 36 vez/veces - [[uso]] de [[eval]]/[[exec]] ([[riesgo]] de… 
