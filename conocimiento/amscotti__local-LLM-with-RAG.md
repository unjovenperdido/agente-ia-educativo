# amscotti/local-LLM-with-RAG

- Estrellas: 291 · Licencia: MIT · Puntuación: 56.15
- Calidad medida (docs, tipos, tests): 55.0/100

## Qué hace y cómo está hecho
Este repositorio tiene 11 archivos Python y 36 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, logging estructurado.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- logging estructurado

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 1 problemas (alta 0, media 0, baja 1); reglas: B112 ×1
- **radon**: 1 bloques complejos (rango C o peor); la peor: _write_summary (bench/cli.py) con 17
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **fail** (3.43s)
- `compileall` → **ok** (0.05s)

## Qué aprendí
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).

## Recuerdos relacionados (de repos anteriores)
- (nota · aaravshah1311/Agent-2) …[CLI] con [argparse], [asyncio] / [funciones] [async], cliente HTTP con requests, [dataclasses], [logging] [estructurado], pruebas con pytest, pruebas con unittest.  ## Patrones y técnicas - [CLI] con…
- (nota · oss-invisible/playwright_mcp) …[CLI] con [argparse], [CLI] con click, [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], pruebas con pytest.  ## Patrones y técnicas - [CLI] con [argparse] - [CLI] con click…
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], cliente HTTP con requests, [dataclasses], [logging] [estructurado], pruebas con pytest, pruebas con unittest.  ## Patrones y técnicas - [CLI] con…
