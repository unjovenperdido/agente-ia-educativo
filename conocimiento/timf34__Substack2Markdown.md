# timf34/Substack2Markdown

- Estrellas: 560 · Licencia: MIT · Puntuación: 60.2
- Calidad medida (docs, tipos, tests): 79.1/100

## Qué hace y cómo está hecho
Este repositorio tiene 2 archivos Python y 69 funciones. Patrones detectados: CLI con argparse, cliente HTTP con requests, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- cliente HTTP con requests
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 89 avisos (más frecuentes: BLE001 ×17, UP006 ×14, UP045 ×11)
- **bandit**: 65 problemas (alta 1, media 9, baja 55); reglas: B101 ×33, B110 ×7, B113 ×5
- **radon**: 8 bloques complejos (rango C o peor); la peor: download_driver_with_requests (substack_scraper.py) con 39
- **vulture**: 6 elementos sin usar (import ×6)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.16s)
- `import_smoke+stub` → **fail** (0.15s)
- `compileall` → **ok** (0.05s)
- `unittest` → **sin_pruebas** (0.04s)
- `pytest` → **fail** (0.41s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 65 problemas (alta 1, media 9, baja 55); reglas: B101 ×33, B110 ×7, B113 ×5
- **complejidad**: Función con complejidad ciclomática 39: difícil de probar y mantener.
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **sin_pruebas**: El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.
- **dependencias**: Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements).

## Recuerdos relacionados (de repos anteriores)
- (nota · lopes/netbox-scanner) …[CLI]] con [[argparse]], [[cliente]] [[HTTP]] con [[requests]], [logging] [estructurado], [[pruebas]] con [pytest], [[pruebas]] con [[unittest]].  ## Patrones y técnicas - [[CLI]] con [[argparse]] - [[cliente]] [[HTTP]] con…
- (nota · jkwill87/mnamer) …[CLI] con [argparse], [cliente] [HTTP] con [requests], dataclasses, [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [cliente] [HTTP] con [requests]…
- (nota · Bee-Mar/mmpm) …[CLI]] con [[argparse]], [[[cliente]]] [[[HTTP]]] con [[[requests]]], [dataclasses], [[logging]] [[estructurado]], [[[pruebas]]] con [[pytest]], [[[pruebas]]] con [[[unittest]]].  ## Patrones y técnicas - [[CLI]] con [[argparse]] - [[[cliente]]] [[[HTTP]…
