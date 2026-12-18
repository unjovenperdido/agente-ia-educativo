# ggozad/oterm

- Estrellas: 2451 · Licencia: MIT · Puntuación: 70.85
- Calidad medida (docs, tipos, tests): 55.2/100

## Qué hace y cómo está hecho
Este repositorio tiene 96 archivos Python y 1063 funciones. Patrones detectados: asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest.

## Patrones y técnicas
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 1020 problemas (alta 1, media 15, baja 1004); reglas: B101 ×1000, B108 ×14, B105 ×2
- **radon**: 10 bloques complejos (rango C o peor); la peor: stream_agent (src/oterm/app/widgets/chat.py) con 26
- **vulture**: 47 elementos sin usar (variable ×47)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 1020 problemas (alta 1, media 15, baja 1004); reglas: B101 ×1000, B108 ×14, B105 ×2
- **complejidad**: Función con complejidad ciclomática 26: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · Aran404/SpotAPI) …CLI con argparse, [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - CLI con argparse - [asyncio] / [funciones] [async]…
- (nota · pikpikcu/airecon) …CLI con argparse, [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - CLI con argparse - [asyncio] / [funciones] [async]…
- (nota · whyisdifficult/jiratui) …CLI con click, [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - CLI con click - [asyncio] / [funciones] [async]…
