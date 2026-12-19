# vitalik/django-ninja

- Estrellas: 9265 · Licencia: MIT · Puntuación: 77.7
- Calidad medida (docs, tipos, tests): 56.9/100

## Qué hace y cómo está hecho
Este repositorio tiene 162 archivos Python y 1617 funciones. Patrones detectados: asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 8 avisos (más frecuentes: UP006 ×5, UP035 ×3)
- **bandit**: 1343 problemas (alta 0, media 2, baja 1341); reglas: B101 ×1318, B105 ×12, B106 ×10
- **radon**: 37 bloques complejos (rango C o peor); la peor: _get_param_type (ninja/signature/details.py) con 28
- **vulture**: 21 elementos sin usar (variable ×21)

## Experimentos (prueba y error)
- `pytest` → **ok** (4.36s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 28: difícil de probar y mantener.
- **exito**: La estrategia 'pytest' pasó (fuerza 1.0).

## Recuerdos relacionados (de repos anteriores)
- (nota · absadiki/subsai) …[dataclasses]], [[[[logging]]]] [[[[estructurado]]]], [[[[pruebas]]]] con [[pytest]], [[[[pruebas]]]] con [[unittest]]… - (nota · nazdridoy/kokoro-tts) …[[CLI]] con [[argparse]], [[[asyncio]]] / [[[funciones]]] [[[async]]], [[dataclasses]], [[[logging]]] [[[estructurado]]], [[[pruebas]]] con… 
- (nota · Ge0rg3/requests-ip-rotator) …[logging]] [[estructurado]] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [[argumento]] [[mutable]] por [[defecto]] ([def] f(x… - (nota · alirezamika/autoscraper) …[requests]], [dataclasses], [[logging]…
- (nota · flyteorg/flytekit) …con click - [asyncio] / [funciones] [async] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [argumento] [mutable] por [defecto] (def f(x…
