# browser-use/browser-use

- Estrellas: 123962 · Licencia: MIT · Puntuación: 84.79
- Calidad medida (docs, tipos, tests): 68.3/100

## Qué hace y cómo está hecho
Este repositorio tiene 77 archivos Python y 2203 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 26 vez/veces

## Herramientas de análisis estático
- **ruff**: 10 avisos (más frecuentes: ASYNC240 ×10)
- **bandit**: 2540 problemas (alta 0, media 42, baja 2498); reglas: B101 ×2324, B603 ×71, B404 ×37
- **radon**: 135 bloques complejos (rango C o peor); la peor: _run (browser_use/agent/service.py) con 50
- **vulture**: 3 elementos sin usar (variable ×3)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.1s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 50: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse] - [asyncio] / [funciones] [async] - cliente HTTP con requests - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con unittest  ## Errores comunes encontrados - [uso] de…
- (nota · anze3db/django-tui) …[uso]]]] de [[[[eval]]]]/[[[exec]]] ([[[riesgo]]… - (nota · [[pytest]]-dev/[[pytest]]) …[[[argparse]]] - [[asyncio]] / [[funciones]] [[async]] - cliente HTTP con requests - [[[dataclasses]]] - [[logging]] [[estructurado]] - [[[pruebas]]] con [[[pytest]]] - [[[pruebas]…
- (nota · tarpas/pytest-testmon) …[uso]] de [[eval]]/[exec]… - (nota · aaravshah1311/Agent-2) …[[CLI]] con [[argparse]], [asyncio] / [funciones] [async], cliente HTTP con requests, [[dataclasses]], [[logging]] [[estructurado]], [[pruebas]] con [[pytest]…
