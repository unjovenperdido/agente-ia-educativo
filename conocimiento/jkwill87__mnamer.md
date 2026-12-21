# jkwill87/mnamer

- Estrellas: 1189 · Licencia: MIT · Puntuación: 74.95
- Calidad medida (docs, tipos, tests): 59.0/100

## Qué hace y cómo está hecho
Este repositorio tiene 40 archivos Python y 487 funciones. Patrones detectados: CLI con argparse, cliente HTTP con requests, dataclasses, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- cliente HTTP con requests
- dataclasses
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 403 problemas (alta 0, media 0, baja 403); reglas: B101 ×403
- **radon**: 7 bloques complejos (rango C o peor); la peor: str_title_case (mnamer/utils.py) con 32
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 32: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse], asyncio / funciones async, [cliente] [HTTP] con [requests], [dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
- (nota · randyzwitch/streamlit-folium) …[CLI] con [argparse], [[cliente]] [[HTTP]] con [[requests]], [[dataclasses]], [[pruebas]] con [[pytest]], [[pruebas]] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [[cliente]] [[HTTP]] con [[requests]]… 
- (nota · Bee-Mar/mmpm) …[CLI]] con [[argparse]], [[[cliente]]] [[[HTTP]]] con [[[requests]]], [[dataclasses]], [[logging]] [[estructurado]], [[[pruebas]]] con [[pytest]], [[[pruebas]]] con [[[unittest]]].  ## Patrones y técnicas - [[CLI]] con [[argparse]] - [[[cliente]]] [[[HTTP]…
