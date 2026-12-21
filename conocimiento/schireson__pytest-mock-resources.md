# schireson/pytest-mock-resources

- Estrellas: 205 · Licencia: MIT · Puntuación: 73.68
- Calidad medida (docs, tipos, tests): 47.1/100

## Qué hace y cómo está hecho
Este repositorio tiene 160 archivos Python y 766 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, cliente HTTP con requests, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- cliente HTTP con requests
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 14 avisos (más frecuentes: RUF022 ×11, UP037 ×1, RUF046 ×1)
- **bandit**: 525 problemas (alta 0, media 7, baja 518); reglas: B101 ×494, B106 ×11, B105 ×9
- **radon**: 6 bloques complejos (rango C o peor); la peor: _parse_s3_command (src/pytest_mock_resources/fixture/redshift/patch/mock_s3_copy.py) con 17
- **vulture**: 10 elementos sin usar (variable ×10)

## Experimentos (prueba y error)
- `unittest` → **fail** (1.11s)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **dependencias**: Falta el módulo 'psycopg2'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], [pruebas] con pytest, [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con…
- (nota · peternaame-boop/ytm-player) …[asyncio]]]]] / [[[[[funciones]]]]] [[[[[async]]]]… - (nota · D4Vinci/Scrapling) …[[[[CLI]]]] con [[[argparse]]], [[[[CLI]]]] con [[click]], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], [[[cliente]]] [[[HTTP]]] con [[[requests]]], [[[[dataclasses]]]], [[[[logging]]]] [[[[estructurado]]]], [[[[pruebas]]]… - (nota…
- (nota · aaravshah1311/Agent-2) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], [pruebas] con pytest, [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con…
