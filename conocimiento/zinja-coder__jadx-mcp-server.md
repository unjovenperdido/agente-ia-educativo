# zinja-coder/jadx-mcp-server

- Estrellas: 883 · Licencia: Apache-2.0 · Puntuación: 73.4
- Calidad medida (docs, tipos, tests): 78.6/100

## Qué hace y cómo está hecho
Este repositorio tiene 20 archivos Python y 150 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, logging estructurado, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- logging estructurado
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 122 avisos (más frecuentes: F811 ×34, UP006 ×17, RUF013 ×14)
- **bandit**: 5 problemas (alta 0, media 1, baja 4); reglas: B110 ×3, B405 ×1, B314 ×1
- **radon**: 5 bloques complejos (rango C o peor); la peor: _poll_progress (src/server/tools/search_tools.py) con 25
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **ok** (1.47s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 25: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · punitarani/fli) …[CLI] con [argparse], [asyncio] / [funciones] [async], dataclasses, [logging] [estructurado], [pruebas] con pytest, [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async]…
- (nota · mldsveda/PyScrappy) …[CLI] con [argparse], [asyncio] / [funciones] [async], dataclasses, [logging] [estructurado], [pruebas] con pytest, [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async]…
- (nota · arben-adm/mcp-sequential-thinking) …[CLI] con [argparse], [asyncio] / [funciones] [async], [logging] [estructurado], [pruebas] con pytest, [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [logging]…
