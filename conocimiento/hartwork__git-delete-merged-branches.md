# hartwork/git-delete-merged-branches

- Estrellas: 923 · Licencia: GPL-3.0 · Puntuación: 75.76
- Calidad medida (docs, tipos, tests): 52.9/100

## Qué hace y cómo está hecho
Este repositorio tiene 20 archivos Python y 133 funciones. Patrones detectados: CLI con argparse, dataclasses, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- dataclasses
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 22 problemas (alta 0, media 0, baja 22); reglas: B101 ×13, B404 ×5, B607 ×2
- **radon**: 2 bloques complejos (rango C o peor); la peor: _find_branches_merged_using_git_cherry (git_delete_merged_branches/_engine.py) con 19
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · ionelmc/pytest-benchmark) …bdd) …[[CLI]] con [[argparse]], [dataclasses], [logging] [estructurado], [[pruebas]] con [pytest], [[pruebas]] con [[unittest]].  ## Patrones y técnicas - [[CLI]] con [[argparse]] - [dataclasses] - [logging] [estructurado] - [[pruebas]] con…
- (nota · pytest-dev/pytest-cov) …bdd) …[[CLI]] con [[argparse]], [dataclasses], logging estructurado, [[pruebas]] con [pytest], [[pruebas]] con [[unittest]].  ## Patrones y técnicas - [[CLI]] con [[argparse]] - [dataclasses] - logging estructurado - [[pruebas]] con…
- (nota · pytest-dev/pytest-bdd) …[CLI] con [argparse], [dataclasses], logging estructurado, [pruebas] con pytest, [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - logging estructurado - [pruebas] con pytest…
