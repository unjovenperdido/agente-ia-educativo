# jasperan/whatsapp-osint

- Estrellas: 1691 · Licencia: MIT · Puntuación: 72.53
- Calidad medida (docs, tipos, tests): 58.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 25 archivos Python y 186 funciones. Patrones detectados: CLI con argparse, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 96 avisos (más frecuentes: UP006 ×50, UP045 ×15, I001 ×14)
- **bandit**: 252 problemas (alta 0, media 5, baja 247); reglas: B101 ×245, B608 ×3, B108 ×1
- **radon**: 5 bloques complejos (rango C o peor); la peor: build_payload (src/whatsapp_beacon/analytics.py) con 30
- **vulture**: 3 elementos sin usar (variable ×3)

## Experimentos (prueba y error)
- `unittest` → **sin_pruebas** (0.35s)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 30: difícil de probar y mantener.
- **sin_pruebas**: El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · ionelmc/pytest-benchmark) …[pytest]-bdd) …[[CLI]] con [[argparse]], [dataclasses], [[logging]] [[estructurado]], [[pruebas]] con [[pytest]], [[pruebas]] con [[unittest]].  ## Patrones y técnicas - [[CLI]] con [[argparse]] - [dataclasses] - [[logging]] [[estructurado]] - [[pruebas]…
- (nota · MemPalace/mempalace) …[CLI] con [argparse], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest]…
- (nota · pytest-dev/pytest-bdd) …[CLI] con [argparse], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest]…
