# Zaloog/kanban-tui

- Estrellas: 293 · Licencia: MIT · Puntuación: 73.33
- Calidad medida (docs, tipos, tests): 66.0/100

## Qué hace y cómo está hecho
Este repositorio tiene 91 archivos Python y 1040 funciones. Patrones detectados: CLI con click, asyncio / funciones async, dataclasses, pruebas con pytest.

## Patrones y técnicas
- CLI con click
- asyncio / funciones async
- dataclasses
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 1062 problemas (alta 0, media 5, baja 1057); reglas: B101 ×1055, B608 ×5, B404 ×1
- **radon**: 33 bloques complejos (rango C o peor); la peor: test_kanbanboard_movement (tests/app_tests/test_board_screen.py) con 35
- **vulture**: 5 elementos sin usar (variable ×5)

## Experimentos (prueba y error)
- `compileall` → **ok** (0.18s)
- `pytest` → **fail** (1.44s)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 35: difícil de probar y mantener.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **dependencias**: Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements).
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · lucafaggianelli/plombery) …[CLI] con [click], [asyncio] / [funciones] [async], [dataclasses], logging estructurado, [pruebas] con [pytest].  ## Patrones y técnicas - [CLI] con [click] - [asyncio] / [funciones] [async] - [dataclasses] - logging estructurado…
- (nota · dymmond/edgy) …[CLI] con [click], [asyncio] / [funciones] [async], [dataclasses], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [click] - [asyncio] / [funciones] [async] - [dataclasses] - [pruebas]…
- (nota · ewels/rich-click) …[CLI] con [click], [asyncio] / [funciones] [async], [dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [click] - [asyncio] / [funciones] [async]…
