# conorluddy/ios-simulator-skill

- Estrellas: 1378 · Licencia: MIT · Puntuación: 71.97
- Calidad medida (docs, tipos, tests): 73.2/100

## Qué hace y cómo está hecho
Este repositorio tiene 73 archivos Python y 893 funciones. Patrones detectados: CLI con argparse, dataclasses, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- dataclasses
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 10 avisos (más frecuentes: PLR0917 ×10)
- **bandit**: 720 problemas (alta 0, media 7, baja 713); reglas: B101 ×599, B603 ×64, B404 ×38
- **radon**: 55 bloques complejos (rango C o peor); la peor: main (ios-simulator-skill/skills/ios-simulator-skill/scripts/build_and_test.py) con 66
- **vulture**: 23 elementos sin usar (variable ×16, import ×7)

## Experimentos (prueba y error)
- `pytest` → **ok** (1.32s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 66: difícil de probar y mantener.
- **exito**: La estrategia 'pytest' pasó (fuerza 1.0).

## Recuerdos relacionados (de repos anteriores)
- (nota · ionelmc/pytest-benchmark) …[pytest]-dev/[pytest]-bdd) …[[CLI]] con [[argparse]], [dataclasses], [logging] [estructurado], [[pruebas]] con [[pytest]], [[pruebas]] con [[unittest]].  ## Patrones y técnicas - [[CLI]] con [[argparse]] - [dataclasses] - [logging…
- (nota · jasperan/whatsapp-osint) …[CLI] con [argparse], [dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - logging estructurado - [pruebas] con [pytest]…
- (nota · pytest-dev/pytest-cov) …[pytest]-dev/[pytest]-bdd) …[[CLI]] con [[argparse]], [dataclasses], logging estructurado, [[pruebas]] con [[pytest]], [[pruebas]] con [[unittest]].  ## Patrones y técnicas - [[CLI]] con [[argparse]] - [dataclasses] - logging…
