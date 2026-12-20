# ebellocchia/bip_utils

- Estrellas: 392 · Licencia: MIT · Puntuación: 75.04
- Calidad medida (docs, tipos, tests): 98.7/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 632 funciones. Patrones detectados: ninguno destacable.

## Patrones y técnicas
- (ninguno detectado)

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 133 problemas (alta 9, media 0, baja 124); reglas: B105 ×98, B101 ×13, B107 ×11
- **radon**: 4 bloques complejos (rango C o peor); la peor: _test_from_seed (tests/bip/bip44_base/test_bip44_base.py) con 14
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.04s)
- `import_smoke+stub` → **fail** (0.09s)
- `import_smoke+stub` → **fail** (0.09s)
- `compileall` → **ok** (0.33s)
- `pytest` → **fail** (0.48s)
- `unittest` → **fail** (0.28s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 9 problema(s) de severidad alta: 133 problemas (alta 9, media 0, baja 124); reglas: B105 ×98, B101 ×13, B107 ×11
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **pruebas**: Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).

## Recuerdos relacionados (de repos anteriores)
- (nota · dbcli/mycli) …[pruebas]**: Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta). - **[exito]**: La estrategia 'compileall' pasó (fuerza 0.3). - **[desconocido]…
- (nota · pytest-dev/pytest-asyncio) …experimentos. - **[desconocido]**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos. - **[exito]**: La estrategia 'compileall' pasó (fuerza 0.3). - **[pruebas]**: Una…
- (nota · aio-libs/aiomonitor) …resultado fail. - **[desconocido]**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos. - **[pruebas]**: Una prueba falló: el comportamiento no coincide con…
