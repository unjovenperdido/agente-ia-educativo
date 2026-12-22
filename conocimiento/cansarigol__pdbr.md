# cansarigol/pdbr

- Estrellas: 350 · Licencia: MIT · Puntuación: 75.31
- Calidad medida (docs, tipos, tests): 44.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 25 archivos Python y 248 funciones. Patrones detectados: asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 207 problemas (alta 1, media 4, baja 202); reglas: B101 ×199, B307 ×2, B105 ×2
- **radon**: 3 bloques complejos (rango C o peor); la peor: _walk (pdbr/diff_command.py) con 14
- **vulture**: 6 elementos sin usar (variable ×6)

## Experimentos (prueba y error)
- `unittest` → **sin_pruebas** (0.28s)
- `import_smoke` → **ok** (0.16s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 207 problemas (alta 1, media 4, baja 202); reglas: B101 ×199, B307 ×2, B105 ×2
- **sin_pruebas**: El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · fastapi/sqlmodel) …[unittest].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] (riesgo…
- (nota · custom-components/pyscript) …[unittest].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] (riesgo…
- (nota · ManiMozaffar/aioclock) …y técnicas - [[asyncio]] / [[funciones]] [[async]] - [[dataclasses]] - [[logging]] [[estructurado]] - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]] ([riesgo] de seguridad… 
