# darrenburns/textual-autocomplete

- Estrellas: 298 · Licencia: MIT · Puntuación: 52.35
- Calidad medida (docs, tipos, tests): 79.2/100

## Qué hace y cómo está hecho
Este repositorio tiene 18 archivos Python y 114 funciones. Patrones detectados: asyncio / funciones async, dataclasses.

## Patrones y técnicas
- asyncio / funciones async
- dataclasses

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 23 avisos (más frecuentes: I001 ×14, UP035 ×3, SIM117 ×2)
- **bandit**: 28 problemas (alta 0, media 0, baja 28); reglas: B101 ×28
- **radon**: 2 bloques complejos (rango C o peor); la peor: _listen_to_messages (textual_autocomplete/_autocomplete.py) con 21
- **vulture**: 1 elementos sin usar (variable ×1)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.17s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 21: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · fastapi/asyncer) …[asyncio] / [funciones] [async], [dataclasses], logging estructurado, pruebas con pytest, pruebas con unittest.  ## Patrones y técnicas - [asyncio] / [funciones] [async] - [dataclasses] - logging estructurado - pruebas con pytest…
- (nota · ggozad/oterm) …[exito]**: La estrategia 'import_smoke' pasó (fuerza 0.7).  ## Recuerdos relacionados (de repos anteriores) - (nota · Aran404/SpotAPI) …CLI con argparse, [[asyncio]] / [[funciones]] [[async]], [[dataclasses]…
- (nota · peternaame-boop/ytm-player) …CLI con click, [asyncio] / [funciones] [async], cliente HTTP con requests, [dataclasses], logging estructurado, pruebas con pytest, pruebas con unittest.  ## Patrones y técnicas - CLI con…
