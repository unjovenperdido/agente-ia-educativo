# google/cloud-forensics-utils

- Estrellas: 512 · Licencia: Apache-2.0 · Puntuación: 83.42
- Calidad medida (docs, tipos, tests): 90.0/100

## Qué hace y cómo está hecho
Este repositorio tiene 124 archivos Python y 814 funciones. Patrones detectados: CLI con argparse, logging estructurado, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- logging estructurado
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 1907 avisos (más frecuentes: UP030 ×489, UP032 ×458, UP006 ×313)
- **bandit**: 37 problemas (alta 2, media 4, baja 31); reglas: B105 ×9, B603 ×9, B311 ×6
- **radon**: 11 bloques complejos (rango C o peor); la peor: _FindResourceByName (libcloudforensics/providers/gcp/internal/compute.py) con 18
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 2 problema(s) de severidad alta: 37 problemas (alta 2, media 4, baja 31); reglas: B105 ×9, B603 ×9, B311 ×6
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · ionelmc/pytest-benchmark) …[CLI] con [argparse], [logging] [estructurado], [pruebas] con pytest, [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [logging] [estructurado] - [pruebas] con pytest - [pruebas] con…
- (nota · pytest-dev/pytest-bdd) …[CLI] con [argparse], dataclasses, [logging] [estructurado], [pruebas] con pytest, [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - dataclasses - [logging] [estructurado] - [pruebas] con pytest…
- (nota · pytest-dev/pytest-cov) …bdd) …[[CLI]] con [[argparse]], dataclasses, [logging] [estructurado], [[pruebas]] con [pytest], [[pruebas]] con [[unittest]].  ## Patrones y técnicas - [[CLI]] con [[argparse]] - dataclasses - [logging] [estructurado] - [[pruebas]] con…
