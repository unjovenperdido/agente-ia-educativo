# flyteorg/flytekit

- Estrellas: 323 · Licencia: Apache-2.0 · Puntuación: 77.08
- Calidad medida (docs, tipos, tests): 61.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 844 funciones. Patrones detectados: CLI con click, asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con click
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 1 vez/veces

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.03s)
- `import_smoke+stub` → **fail** (0.03s)
- `compileall` → **ok** (1.05s)
- `unittest` → **fail** (0.28s)
- `unittest+stub` → **fail** (0.28s)
- `pytest` → **fail** (0.28s)

## Qué aprendí
- **correccion**: Se creó un stub para 'rich' y se reintentó: resultado fail.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **correccion**: Se creó un stub para 'mock' y se reintentó: resultado fail.
- **pruebas**: Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.

## Recuerdos relacionados (de repos anteriores)
- (nota · oss-invisible/playwright_mcp) …Scrapling) …[[CLI]] con [argparse], [[CLI]] con [[click]], [[[asyncio]]] / [[[funciones]]] [[[async]]], cliente HTTP con requests, [[dataclasses]], [[[logging]]] [[[estructurado]]], [[[pruebas]]] con [[pytest]], [[[pruebas]]] con [unittest]… - (nota…
- (nota · absadiki/subsai) …[dataclasses]], [[[[logging]]]] [[[[estructurado]]]], [[[[pruebas]]]] con [[pytest]], [[[[pruebas]]]] con [[unittest]]… - (nota · nazdridoy/kokoro-tts) …[[[CLI]]] con [[argparse]], [[[asyncio]]] / [[[funciones]]] [[[async]]], [[dataclasses]], [[[logging]]] [[[estructurado]]], [[[pruebas]]] con… 
- (nota · tinyfish-io/agentql) …[CLI] con argparse - [CLI] con [click]… - (nota · nazdridoy/kokoro-tts) …argparse, [[[asyncio]]] / [[[funciones]]] [[[async]]], [dataclasses], [[logging]] [[estructurado]], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones…
