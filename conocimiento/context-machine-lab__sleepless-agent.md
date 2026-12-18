# context-machine-lab/sleepless-agent

- Estrellas: 843 · Licencia: MIT · Puntuación: 57.4
- Calidad medida (docs, tipos, tests): 69.7/100

## Qué hace y cómo está hecho
Este repositorio tiene 42 archivos Python y 432 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, cliente HTTP con requests, dataclasses, logging estructurado.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- cliente HTTP con requests
- dataclasses
- logging estructurado

## Errores comunes encontrados
- except: sin tipo (oculta errores): 4 vez/veces

## Herramientas de análisis estático
- **ruff**: 720 avisos (más frecuentes: UP045 ×209, UP006 ×122, BLE001 ×117)
- **bandit**: 24 problemas (alta 0, media 0, baja 24); reglas: B603 ×8, B607 ×5, B110 ×5
- **radon**: 28 bloques complejos (rango C o peor); la peor: command_check (src/sleepless_agent/interfaces/cli.py) con 58
- **vulture**: 2 elementos sin usar (import ×2)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 58: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], pruebas con pytest, pruebas con unittest.  ## Patrones y técnicas - [CLI] con…
- (nota · aaravshah1311/Agent-2) …[CLI] con [argparse] - [asyncio] / [funciones] [async] - [cliente] [HTTP] con [requests] - [dataclasses] - [logging] [estructurado] - pruebas con pytest - pruebas con unittest  ## Errores comunes encontrados - [except]: sin…
- (nota · rishabhops/CipherElite) …[argparse]] - [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]… - (nota · D4Vinci/Scrapling) …[[CLI]] con [[argparse]], [[CLI]] con [click], [[[asyncio]]] / [[[funciones]]] [[[async]]], [[cliente]] [[HTTP]] con [[requests]], [[[dataclasses]]], [[[logging]]] [[[estructurado]]], [pruebas… 
