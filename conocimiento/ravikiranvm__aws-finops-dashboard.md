# ravikiranvm/aws-finops-dashboard

- Estrellas: 1280 · Licencia: MIT · Puntuación: 84.28
- Calidad medida (docs, tipos, tests): 73.2/100

## Qué hace y cómo está hecho
Este repositorio tiene 12 archivos Python y 57 funciones. Patrones detectados: CLI con argparse, cliente HTTP con requests.

## Patrones y técnicas
- CLI con argparse
- cliente HTTP con requests

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 311 avisos (más frecuentes: UP006 ×105, UP045 ×66, BLE001 ×43)
- **bandit**: 4 problemas (alta 0, media 0, baja 4); reglas: B110 ×4
- **radon**: 11 bloques complejos (rango C o peor); la peor: _run_audit_report (aws_finops_dashboard/dashboard_runner.py) con 47
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 47: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · context-machine-lab/sleepless-agent) …[CLI] con [argparse], asyncio / funciones async, [cliente] [HTTP] con [requests], dataclasses, logging estructurado.  ## Patrones y técnicas - [CLI] con [argparse] - asyncio / funciones async - [cliente] [HTTP]…
- (nota · pytest-dev/pytest) …[CLI] con [argparse], asyncio / funciones async, [cliente] [HTTP] con [requests], dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.  ## Patrones y técnicas - [CLI] con…
- (nota · peternaame-boop/ytm-player) …funciones]]]] [[[[async]]]… - (nota · D4Vinci/Scrapling) …[[[[CLI]]]] con [[[argparse]]], [[[[CLI]]]] con [[click]], [[[asyncio]]] / [[[funciones]]] [[[async]]], [[[cliente]]] [[[HTTP]]] con [[[requests]]], [[[dataclasses]]], [[[logging]]] [[[estructurado]]], [[[pruebas]]… - (nota… - (nota…
