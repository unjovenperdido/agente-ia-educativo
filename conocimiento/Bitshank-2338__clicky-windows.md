# Bitshank-2338/clicky-windows

- Estrellas: 344 · Licencia: MIT · Puntuación: 67.41
- Calidad medida (docs, tipos, tests): 53.9/100

## Qué hace y cómo está hecho
Este repositorio tiene 117 archivos Python y 1459 funciones. Patrones detectados: asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 760 avisos (más frecuentes: BLE001 ×203, I001 ×163, UP045 ×59)
- **bandit**: 841 problemas (alta 0, media 5, baja 836); reglas: B101 ×730, B110 ×59, B105 ×11
- **radon**: 95 bloques complejos (rango C o peor); la peor: _process_query (companion_manager.py) con 210
- **vulture**: 9 elementos sin usar (import ×8, variable ×1)

## Experimentos (prueba y error)
- `pytest` → **fail** (0.94s)
- `import_smoke` → **fail** (0.51s)
- `compileall` → **ok** (0.29s)
- `unittest` → **sin_pruebas** (0.07s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 210: difícil de probar y mantener.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **sin_pruebas**: El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.

## Recuerdos relacionados (de repos anteriores)
- (nota · fastapi/sqlmodel) …[unittest].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] (riesgo…
- (nota · artbyjazi/autoclip) …encontrados - [[uso]] de [[eval]]/[[exec]] ([riesgo]… - (nota · fastapi/sqlmodel) …y técnicas - [[asyncio]] / [[funciones]] [[async]] - [[dataclasses]] - [[logging]] [[estructurado]] - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## Errores…
- (nota · custom-components/pyscript) …[unittest].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec] (riesgo…
