# securisec/chepy

- Estrellas: 1061 · Licencia: GPL-3.0 · Puntuación: 69.88
- Calidad medida (docs, tipos, tests): 65.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 79 archivos Python y 1167 funciones. Patrones detectados: CLI con argparse, cliente HTTP con requests, logging estructurado.

## Patrones y técnicas
- CLI con argparse
- cliente HTTP con requests
- logging estructurado

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 1 vez/veces
- except: sin tipo (oculta errores): 17 vez/veces
- argumento mutable por defecto (def f(x=[])): 14 vez/veces

## Herramientas de análisis estático
- **ruff**: 1042 avisos (más frecuentes: PYI019 ×439, UP007 ×153, I001 ×53)
- **bandit**: 894 problemas (alta 3, media 3, baja 888); reglas: B101 ×876, B311 ×4, B112 ×3
- **radon**: 24 bloques complejos (rango C o peor); la peor: main (chepy/__main__.py) con 24
- **vulture**: 3 elementos sin usar (variable ×3)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.12s)
- `import_smoke+stub` → **fail** (0.11s)
- `compileall` → **ok** (0.17s)
- `pytest` → **fail** (0.34s)
- `unittest` → **fail** (0.17s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 3 problema(s) de severidad alta: 894 problemas (alta 3, media 3, baja 888); reglas: B101 ×876, B311 ×4, B112 ×3
- **complejidad**: Función con complejidad ciclomática 24: difícil de probar y mantener.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **pruebas**: Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).

## Recuerdos relacionados (de repos anteriores)
- (nota · seleniumbase/SeleniumBase) …[uso]] de [[eval]]/[[exec]] ([[riesgo]] de [[seguridad]]): 22… - (nota · aaravshah1311/Agent-2) …[CLI] con [argparse], asyncio / funciones async, [[cliente]] [[HTTP]] con [[requests]], dataclasses, [[logging]…
- (nota · tarpas/pytest-testmon) …comunes encontrados - [[[uso]]] de [[[eval]]]/[[[exec]]] ([[[riesgo]]… - (nota · pytest-dev/pytest) …[[argparse]] - asyncio / funciones async - [cliente] [HTTP] con [requests] - [dataclasses] - [[logging]] [[estructurado]] - [pruebas] con…
- (nota · browser-use/browser-use) …django-tui) …[[uso]]]]] de [[[[[eval]]]]]/[[[[exec]]]] ([[[[riesgo]]]… - (nota · [[pytest]]-dev/[[pytest]]) …[[[[argparse]]]] - [[asyncio]] / [[funciones]] [[async]] - [cliente] [HTTP] con [requests] - [[[dataclasses]]] - [[[logging]]] [[[estructurado]]] - [[[pruebas]]] con…
