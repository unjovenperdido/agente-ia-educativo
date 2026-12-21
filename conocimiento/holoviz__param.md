# holoviz/param

- Estrellas: 527 · Licencia: BSD-3-Clause · Puntuación: 84.05
- Calidad medida (docs, tipos, tests): 47.7/100

## Qué hace y cómo está hecho
Este repositorio tiene 79 archivos Python y 4258 funciones. Patrones detectados: asyncio / funciones async, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- asyncio / funciones async
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 6 vez/veces
- uso de eval/exec (riesgo de seguridad): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 3953 problemas (alta 2, media 12, baja 3939); reglas: B101 ×3911, B301 ×8, B603 ×7
- **radon**: 113 bloques complejos (rango C o peor); la peor: _resolve (param/reactive.py) con 51
- **vulture**: 43 elementos sin usar (variable ×43)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.17s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 2 problema(s) de severidad alta: 3953 problemas (alta 2, media 12, baja 3939); reglas: B101 ×3911, B301 ×8, B603 ×7
- **complejidad**: Función con complejidad ciclomática 51: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · gidgethub/gidgethub) …[unittest]].  ## Patrones y técnicas - [[asyncio]] / [[funciones]] [[async]] - dataclasses - [logging] [estructurado] - [[pruebas]] con [[pytest]] - [[pruebas]] con [[unittest]]  ## Errores comunes encontrados - [[argumento]] [[mutable]] por [[defecto]] ([[def]…
- (nota · benavlabs/fastcrud) …[unittest].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [argumento] [mutable] por [defecto] ([def] f…
- (nota · absadiki/subsai) …[logging]]] [[[estructurado]]] - [[pruebas]] con [pytest] - [[pruebas]] con [[unittest]]  ## Errores comunes encontrados - [[[argumento]]] [[[mutable]]] por [[[defecto]]] ([[[def]]] f(x… - (nota · alirezamika/autoscraper) …[requests]], dataclasses, [[[logging]…
