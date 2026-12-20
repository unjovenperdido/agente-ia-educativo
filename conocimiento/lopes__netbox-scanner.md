# lopes/netbox-scanner

- Estrellas: 212 · Licencia: MIT · Puntuación: 63.2
- Calidad medida (docs, tipos, tests): 49.7/100

## Qué hace y cómo está hecho
Este repositorio tiene 10 archivos Python y 34 funciones. Patrones detectados: CLI con argparse, cliente HTTP con requests, logging estructurado, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- cliente HTTP con requests
- logging estructurado
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 57 avisos (más frecuentes: LOG015 ×21, I001 ×8, UP004 ×8)
- **bandit**: 2 problemas (alta 0, media 2, baja 0); reglas: B323 ×1, B310 ×1
- **radon**: 1 bloques complejos (rango C o peor); la peor: sync_docker (nbs/__init__.py) con 40
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.15s)
- `import_smoke+stub` → **fail** (0.15s)
- `compileall` → **ok** (0.05s)
- `unittest` → **fail** (0.05s)
- `pytest` → **fail** (0.24s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 40: difícil de probar y mantener.
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.
- **dependencias**: Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse], asyncio / funciones async, [cliente] [HTTP] con [requests], dataclasses, [logging] [estructurado], [pruebas] con pytest, [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
- (nota · piskvorky/smart_open) …[CLI] con [argparse], [cliente] [HTTP] con [requests], [logging] [estructurado], [pruebas] con pytest, [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [cliente] [HTTP] con…
- (nota · google/etils) …[CLI] con [argparse], [cliente] [HTTP] con [requests], dataclasses, [logging] [estructurado], [pruebas] con pytest, [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [cliente] [HTTP]…
