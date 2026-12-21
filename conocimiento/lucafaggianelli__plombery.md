# lucafaggianelli/plombery

- Estrellas: 663 · Licencia: MIT · Puntuación: 75.95
- Calidad medida (docs, tipos, tests): 71.7/100

## Qué hace y cómo está hecho
Este repositorio tiene 79 archivos Python y 416 funciones. Patrones detectados: CLI con click, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest.

## Patrones y técnicas
- CLI con click
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 240 avisos (más frecuentes: UP045 ×84, I001 ×51, UP006 ×34)
- **bandit**: 210 problemas (alta 0, media 2, baja 208); reglas: B101 ×198, B603 ×4, B607 ×3
- **radon**: 6 bloques complejos (rango C o peor); la peor: handle_task_completion (src/plombery/orchestrator/__init__.py) con 24
- **vulture**: 10 elementos sin usar (variable ×10)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 24: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · ewels/rich-click) …[CLI] con [click], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [click] - [asyncio] / [funciones] [async]…
- (nota · pallets/click) …[click]) …[[CLI]] con [[click]], [asyncio] / [funciones] [async], [[dataclasses]], [[logging]] [[estructurado]], [[pruebas]] con [[pytest]], [[pruebas]] con [unittest].  ## Patrones y técnicas - [[CLI]] con [[click]] - [asyncio] / [funciones]…
- (nota · whyisdifficult/jiratui) …[CLI] con [click], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [click] - [asyncio] / [funciones] [async]…
