# swansonk14/typed-argument-parser

- Estrellas: 632 · Licencia: MIT · Puntuación: 76.83
- Calidad medida (docs, tipos, tests): 63.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 14 archivos Python y 677 funciones. Patrones detectados: CLI con argparse, dataclasses, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- dataclasses
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 55 problemas (alta 1, media 2, baja 52); reglas: B101 ×21, B603 ×14, B607 ×13
- **radon**: 7 bloques complejos (rango C o peor); la peor: _add_argument (src/tap/tap.py) con 49
- **vulture**: 7 elementos sin usar (variable ×7)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 55 problemas (alta 1, media 2, baja 52); reglas: B101 ×21, B603 ×14, B607 ×13
- **complejidad**: Función con complejidad ciclomática 49: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · MemPalace/mempalace) …[CLI] con [argparse], [dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - logging estructurado - [pruebas] con [pytest]…
- (nota · gorakhargosh/watchdog) …[CLI] con [argparse], [dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - logging estructurado - [pruebas] con [pytest]…
- (nota · reubano/csv2ofx) …[CLI]] con [[argparse]], [dataclasses], logging estructurado, [[pruebas]] con [[pytest]], [[pruebas]] con [unittest].  ## Patrones y técnicas - [[CLI]] con [[argparse]] - [dataclasses] - logging estructurado - [[pruebas]] con [[pytest]…
