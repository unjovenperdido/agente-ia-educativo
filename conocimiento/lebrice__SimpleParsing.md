# lebrice/SimpleParsing

- Estrellas: 553 · Licencia: MIT · Puntuación: 68.38
- Calidad medida (docs, tipos, tests): 65.9/100

## Qué hace y cómo está hecho
Este repositorio tiene 152 archivos Python y 951 funciones. Patrones detectados: CLI con argparse, dataclasses, logging estructurado, pruebas con pytest.

## Patrones y técnicas
- CLI con argparse
- dataclasses
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 21 avisos (más frecuentes: I001 ×14, E721 ×4, UP031 ×3)
- **bandit**: 1017 problemas (alta 0, media 10, baja 1007); reglas: B101 ×998, B108 ×6, B403 ×4
- **radon**: 47 bloques complejos (rango C o peor); la peor: get_arg_options (simple_parsing/wrappers/field_wrapper.py) con 37
- **vulture**: 37 elementos sin usar (variable ×37)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.17s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 37: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · allure-framework/allure-python) …técnicas - [[CLI]] con [[argparse]] - [dataclasses] - [logging] [estructurado] - [[pruebas]] con [[pytest]] - [[pruebas]] con unittest  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]] ([[riesgo]] de [[seguridad]]): 1…
- (nota · ariebovenberg/whenever) …[uso]]] de [[[eval]]]/[[[exec]]] ([[[riesgo]]] de [[[seguridad]]]): 1… - (nota · tarpas/[pytest]-testmon) …técnicas - [[CLI]] con [[argparse]] - [dataclasses] - [logging] [estructurado] - [[pruebas]] con [[pytest]] - [[pruebas]] con…
- (nota · emirmrkaljevic/usb-rea) …técnicas - [[[CLI]]] con [[[argparse]]] - [[dataclasses]] - [logging] [estructurado] - [[[pruebas]]] con [[[pytest]]] - [[[pruebas]]] con [unittest]  ## Errores comunes encontrados - [[[uso]]] de [[[eval]]]/[[[exec]]] ([[[riesgo]]] de [[[seguridad]]]): 1…
