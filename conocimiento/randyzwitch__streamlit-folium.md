# randyzwitch/streamlit-folium

- Estrellas: 589 · Licencia: MIT · Puntuación: 76.0
- Calidad medida (docs, tipos, tests): 65.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 32 archivos Python y 67 funciones. Patrones detectados: cliente HTTP con requests, dataclasses, pruebas con pytest.

## Patrones y técnicas
- cliente HTTP con requests
- dataclasses
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 27 avisos (más frecuentes: PLC0415 ×27)
- **bandit**: 41 problemas (alta 0, media 6, baja 35); reglas: B101 ×28, B113 ×6, B311 ×4
- **radon**: 1 bloques complejos (rango C o peor); la peor: st_folium (streamlit_folium/__init__.py) con 23
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.8s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 23: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · zh-plus/openlrc) …[cliente]]]] [[[[HTTP]]]] con [[[[requests]]]], [[logging]] [[estructurado]]…  - (nota · [pytest]-dev/[pytest]) …CLI con argparse, asyncio / funciones async, [[cliente]] [[HTTP]] con [[requests]], [[dataclasses]], [logging] [estructurado], [[pruebas]…
- (nota · arnaudmiribel/streamlit-extras) …[cliente] [HTTP] con [requests], [dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [cliente] [HTTP] con [requests] - [dataclasses] - logging estructurado - [pruebas]…
- (nota · Panniantong/Agent-Reach) …CLI con argparse, [cliente] [HTTP] con [requests], [dataclasses], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - CLI con argparse - [cliente] [HTTP] con [requests]…
