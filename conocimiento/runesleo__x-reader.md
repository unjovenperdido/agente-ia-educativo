# runesleo/x-reader

- Estrellas: 1050 · Licencia: MIT · Puntuación: 78.65
- Calidad medida (docs, tipos, tests): 58.3/100

## Qué hace y cómo está hecho
Este repositorio tiene 88 archivos Python y 1111 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, cliente HTTP con requests, dataclasses, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- cliente HTTP con requests
- dataclasses
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 487 avisos (más frecuentes: SIM117 ×85, ISC004 ×82, I001 ×60)
- **bandit**: 125 problemas (alta 3, media 22, baja 100); reglas: B603 ×36, B404 ×19, B105 ×17
- **radon**: 105 bloques complejos (rango C o peor); la peor: _style_context (x_reader/fetchers/jina.py) con 278
- **vulture**: 7 elementos sin usar (variable ×5, import ×2)

## Experimentos (prueba y error)
- `unittest` → **fail** (0.12s)
- `unittest+stub` → **fail** (0.12s)
- `pytest` → **fail** (0.37s)
- `import_smoke` → **fail** (0.12s)
- `import_smoke+stub` → **fail** (0.12s)
- `compileall` → **ok** (0.32s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 3 problema(s) de severidad alta: 125 problemas (alta 3, media 22, baja 100); reglas: B603 ×36, B404 ×19, B105 ×17
- **complejidad**: Función con complejidad ciclomática 278: difícil de probar y mantener.
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.
- **dependencias**: Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements).
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse] - [asyncio] / [funciones] [async] - [cliente] [HTTP] con [requests] - [dataclasses] - logging estructurado - [pruebas] con pytest - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de…
- (nota · vibheksoni/stealth-browser-mcp) …[pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [cliente] [HTTP] con [requests] - [dataclasses] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso]…
- (nota · aaravshah1311/Agent-2) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], logging estructurado, [pruebas] con pytest, [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
