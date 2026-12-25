# vibheksoni/stealth-browser-mcp

- Estrellas: 3451 · Licencia: MIT · Puntuación: 82.13
- Calidad medida (docs, tipos, tests): 80.7/100

## Qué hace y cómo está hecho
Este repositorio tiene 72 archivos Python y 839 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, cliente HTTP con requests, dataclasses, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- cliente HTTP con requests
- dataclasses
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 3 vez/veces
- except: sin tipo (oculta errores): 4 vez/veces

## Herramientas de análisis estático
- **ruff**: 1330 avisos (más frecuentes: UP006 ×544, UP045 ×294, BLE001 ×173)
- **bandit**: 46 problemas (alta 0, media 4, baja 42); reglas: B110 ×27, B112 ×5, B105 ×4
- **radon**: 42 bloques complejos (rango C o peor); la peor: extract_element_styles_cdp (src/stealth_browser_mcp/element_cloner.py) con 39
- **vulture**: 5 elementos sin usar (variable ×5)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 39: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse] - [asyncio] / [funciones] [async] - [cliente] [HTTP] con [requests] - [dataclasses] - logging estructurado - [pruebas] con pytest - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de…
- (nota · aaravshah1311/Agent-2) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], logging estructurado, [pruebas] con pytest, [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
- (nota · google/etils) …[CLI]] con [[argparse]] - [asyncio] / [funciones] [async] - [[cliente]] [[HTTP]] con [[requests]] - [[dataclasses]] - [logging] [estructurado] - [[pruebas]] con [pytest] - [[pruebas]] con [[unittest]]  ## Errores comunes encontrados - [[uso]] de…
