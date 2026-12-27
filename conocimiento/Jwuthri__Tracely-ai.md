# Jwuthri/Tracely-ai

- Estrellas: 1116 · Licencia: MIT · Puntuación: 71.33
- Calidad medida (docs, tipos, tests): 55.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 3433 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 1 avisos (más frecuentes: F402 ×1)
- **bandit**: 7131 problemas (alta 1, media 139, baja 6991); reglas: B101 ×6806, B608 ×119, B105 ×103
- **radon**: 472 bloques complejos (rango C o peor); la peor: _realism (backend/tracely/services/audit_service.py) con 112
- **vulture**: 92 elementos sin usar (variable ×92)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 7131 problemas (alta 1, media 139, baja 6991); reglas: B101 ×6806, B608 ×119, B105 ×103
- **complejidad**: Función con complejidad ciclomática 112: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · anze3db/django-tui) …[dataclasses], [pruebas] con [pytest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [dataclasses] - [pruebas] con [pytest]  ## Errores comunes encontrados - [uso] de [eval]/[exec]…
- (nota · python-cmd2/cmd2) …[unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [asyncio] / [funciones] [async] - [dataclasses] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [uso] de [eval]/[exec]…
- (nota · Andarius/piou) …tui) …[[pytest]].  ## Patrones y técnicas - [CLI] con [argparse] - [[asyncio]] / [[funciones]] [[async]] - [[dataclasses]] - [[pruebas]] con [[pytest]]  ## Errores comunes encontrados - [[uso]] de [[eval]]/[[exec]] ([riesgo] de…
