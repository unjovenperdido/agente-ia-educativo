# alexpovel/ancv

- Estrellas: 268 · Licencia: MIT · Puntuación: 60.9
- Calidad medida (docs, tipos, tests): 87.2/100

## Qué hace y cómo está hecho
Este repositorio tiene 27 archivos Python y 103 funciones. Patrones detectados: asyncio / funciones async, cliente HTTP con requests, dataclasses, logging estructurado, pruebas con pytest.

## Patrones y técnicas
- asyncio / funciones async
- cliente HTTP con requests
- dataclasses
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 171 avisos (más frecuentes: UP045 ×137, PIE790 ×5, B008 ×3)
- **bandit**: 51 problemas (alta 0, media 4, baja 47); reglas: B101 ×46, B104 ×3, B105 ×1
- **radon**: 4 bloques complejos (rango C o peor); la peor: _ (ancv/visualization/templates.py) con 14
- **vulture**: 3 elementos sin usar (variable ×3)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …CLI con argparse, [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - CLI con…
- (nota · peternaame-boop/ytm-player) …CLI con click, [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - CLI con…
- (nota · juftin/browsr) …CLI con click, [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - CLI con…
