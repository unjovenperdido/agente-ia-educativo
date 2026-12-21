# python-attrs/attrs

- Estrellas: 5896 · Licencia: MIT · Puntuación: 91.12
- Calidad medida (docs, tipos, tests): 63.6/100

## Qué hace y cómo está hecho
Este repositorio tiene 58 archivos Python y 1158 funciones. Patrones detectados: pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 1165 problemas (alta 0, media 16, baja 1149); reglas: B101 ×1139, B301 ×14, B403 ×6
- **radon**: 22 bloques complejos (rango C o peor); la peor: _attrs_to_init_script (src/attr/_make.py) con 46
- **vulture**: 2 elementos sin usar (variable ×2)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 46: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · allure-framework/allure-python) …1… - (nota · seleniumbase/SeleniumBase) …[[pruebas]]] con [[[pytest]]] - [[[pruebas]]] con [unittest]  ## Errores comunes encontrados - [[[uso]]] de [[[eval]]]/[[[exec]]] ([[[riesgo]]] de [[[seguridad]]]): 22… - (nota · aaravshah1311/Agent…
- (nota · ariebovenberg/whenever) …[pruebas]] con [[pytest]] - [[pruebas]] con [[unittest]]  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]] ([[riesgo]] de [[seguridad]]): 1… - (nota · strawberry-graphql/strawberry) …[[pytest]]]-dev/[[[pytest]…
- (nota · simonw/sqlite-utils) …[unittest].  ## Patrones y técnicas - CLI con click - dataclasses - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] ([riesgo] de [seguridad]…
