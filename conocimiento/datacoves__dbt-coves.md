# datacoves/dbt-coves

- Estrellas: 283 · Licencia: Apache-2.0 · Puntuación: 76.82
- Calidad medida (docs, tipos, tests): 53.2/100

## Qué hace y cómo está hecho
Este repositorio tiene 84 archivos Python y 731 funciones. Patrones detectados: CLI con argparse, cliente HTTP con requests, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- cliente HTTP con requests
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 3 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 400 problemas (alta 3, media 12, baja 385); reglas: B101 ×310, B105 ×26, B603 ×25
- **radon**: 27 bloques complejos (rango C o peor); la peor: parse_args (dbt_coves/utils/flags.py) con 136
- **vulture**: 7 elementos sin usar (variable ×7)

## Experimentos (prueba y error)
- `pytest` → **fail** (3.76s)
- `pytest+stub` → **fail** (3.18s)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 3 problema(s) de severidad alta: 400 problemas (alta 3, media 12, baja 385); reglas: B101 ×310, B105 ×26, B603 ×25
- **complejidad**: Función con complejidad ciclomática 136: difícil de probar y mantener.
- **dependencias**: Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements).
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · absadiki/subsai) …[dataclasses], [[[logging]]… - (nota · pndurette/gTTS) …[[CLI]] con click - [cliente] [HTTP] con [requests] - [[logging]] [[estructurado]] - [[pruebas]] con [pytest] - [[pruebas]] con [[unittest]]  ## Errores comunes encontrados - [[argumento]…
- (nota · Ge0rg3/requests-ip-rotator) …[requests]]], [dataclasses], [[logging]] [[estructurado]], [[pruebas]] con [[pytest]], [[pruebas]] con [unittest].  ## Patrones y… - (nota · pndurette/gTTS) …[CLI] con click, [[[cliente]]] [[[HTTP]]] con [[[requests]]], [[logging]] [[estructurado]]… 
- (nota · pytest-dev/pytest) …[CLI] con [argparse], asyncio / funciones async, [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
