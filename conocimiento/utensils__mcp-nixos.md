# utensils/mcp-nixos

- Estrellas: 910 · Licencia: MIT · Puntuación: 78.14
- Calidad medida (docs, tipos, tests): 62.2/100

## Qué hace y cómo está hecho
Este repositorio tiene 36 archivos Python y 719 funciones. Patrones detectados: asyncio / funciones async, cliente HTTP con requests, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- asyncio / funciones async
- cliente HTTP con requests
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 1041 problemas (alta 0, media 7, baja 1034); reglas: B101 ×1027, B108 ×5, B110 ×3
- **radon**: 46 bloques complejos (rango C o peor); la peor: nix (mcp_nixos/server.py) con 74
- **vulture**: 2 elementos sin usar (variable ×2)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.12s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 74: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …CLI con argparse, [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], dataclasses, logging estructurado, [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - CLI con…
- (nota · rushindrasinha/youtube-shorts-pipeline) …CLI con argparse, [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], dataclasses, logging estructurado, [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - CLI con…
- (nota · qwertyquerty/pypresence) …[asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - [cliente] [HTTP] con [requests] - [pruebas]…
