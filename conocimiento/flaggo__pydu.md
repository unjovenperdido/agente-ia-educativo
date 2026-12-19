# flaggo/pydu

- Estrellas: 335 · Licencia: MIT · Puntuación: 79.05
- Calidad medida (docs, tipos, tests): 47.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 52 archivos Python y 412 funciones. Patrones detectados: logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- except: sin tipo (oculta errores): 5 vez/veces

## Herramientas de análisis estático
- **ruff**: 316 avisos (más frecuentes: I001 ×62, UP035 ×30, UP006 ×24)
- **bandit**: 371 problemas (alta 2, media 7, baja 362); reglas: B101 ×359, B604 ×6, B404 ×3
- **radon**: 9 bloques complejos (rango C o peor); la peor: super_len (pydu/misc.py) con 15
- **vulture**: 21 elementos sin usar (variable ×17, import ×4)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 2 problema(s) de severidad alta: 371 problemas (alta 2, media 7, baja 362); reglas: B101 ×359, B604 ×6, B404 ×3
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · qurit/rt-utils) …[logging]]] [[[estructurado]]]… - (nota · dosisod/refurb) …técnicas - asyncio / funciones async - [[dataclasses]] - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## [[[Errores]]] comunes encontrados - [[[except]]]: [[[sin]]] [[[tipo]]] ([[[oculta]]] [[[errores]]… 
- (nota · ScrapeGraphAI/scrapecraft) …requests]]], [[[logging]]] [[[estructurado]]]… - (nota · dosisod/refurb) …técnicas - [asyncio] / [funciones] [async] - [dataclasses] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## [[Errores]] comunes encontrados - [[[except]]]: [[[sin]]] [[[tipo]]] ([[[oculta]]… 
- (nota · nbQA-dev/nbQA) …[pruebas]] con [[pytest]] - [[pruebas]] con [[unittest]]  ## [[Errores]] comunes encontrados - [[except]]: [[sin]] [[tipo]] ([[oculta]]… - (nota · pndurette/gTTS) …[[pruebas]] con [[pytest]] - [[pruebas]] con [[unittest]]  ## [[Errores]] comunes…
