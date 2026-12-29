# RobertCraigie/pyright-python

- Estrellas: 285 · Licencia: MIT · Puntuación: 72.77
- Calidad medida (docs, tipos, tests): 73.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 24 archivos Python y 106 funciones. Patrones detectados: CLI con argparse, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 91 problemas (alta 0, media 1, baja 90); reglas: B101 ×61, B603 ×19, B404 ×7
- **radon**: 2 bloques complejos (rango C o peor); la peor: _prepare_request (src/pyright/_mureq.py) con 16
- **vulture**: 2 elementos sin usar (import ×2)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.07s)

## Qué aprendí
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · ionelmc/pytest-benchmark) …[CLI] con [argparse], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con…
- (nota · zohaibbashir/Google-Maps-Scrapper) …[argparse]], [dataclasses], [[[logging]]] [[[estructurado]]… - (nota · oss-invisible/playwright_mcp) …[[CLI]] con [[argparse]], [[CLI]] con click, asyncio / funciones async, [dataclasses], [[logging]] [[estructurado]], [pruebas] con [pytest]…
- (nota · JetBrains/qodana-cli) …[pytest]-benchmark) …[[CLI]] con [[argparse]], [[logging]] [[estructurado]], [[pruebas]] con [[pytest]], [[pruebas]] con [unittest].  ## Patrones y técnicas - [[CLI]] con [[argparse]] - [[logging]] [[estructurado]] - [[pruebas]] con [[pytest]…
