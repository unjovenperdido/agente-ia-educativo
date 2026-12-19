# qurit/rt-utils

- Estrellas: 262 · Licencia: MIT · Puntuación: 80.9
- Calidad medida (docs, tipos, tests): 70.8/100

## Qué hace y cómo está hecho
Este repositorio tiene 36 archivos Python y 392 funciones. Patrones detectados: dataclasses, logging estructurado, pruebas con pytest.

## Patrones y técnicas
- dataclasses
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- except: sin tipo (oculta errores): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 178 avisos (más frecuentes: UP006 ×53, I001 ×31, TRY002 ×25)
- **bandit**: 301 problemas (alta 0, media 0, baja 301); reglas: B101 ×300, B112 ×1
- **radon**: 6 bloques complejos (rango C o peor); la peor: _require_reconstructed_tomo (rt_utils/multiframe.py) con 13
- **vulture**: 3 elementos sin usar (import ×2, variable ×1)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.37s)
- `compileall` → **ok** (0.08s)
- `pytest` → **fail** (0.47s)
- `unittest` → **fail** (0.34s)

## Qué aprendí
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.

## Recuerdos relacionados (de repos anteriores)
- (nota · ScrapeGraphAI/scrapecraft) …requests]]], [[[logging]]] [[[estructurado]]]… - (nota · dosisod/refurb) …técnicas - [asyncio] / [funciones] [async] - [[dataclasses]] - [pruebas] con [pytest] - [pruebas] con unittest  ## [[Errores]] comunes encontrados - [[[except]]]: [[[sin]]] [[[tipo]]] ([[[oculta]]… 
- (nota · nbQA-dev/nbQA) …1 vez/veces - [[except]]: [[sin]] [[tipo]] ([[oculta]] [[errores]]… - (nota · TheBlewish/Automated-AI-Web-Researcher-Ollama) …técnicas - asyncio / funciones async - [[dataclasses]] - [[pruebas]] con [[pytest]] - [[pruebas]…
- (nota · TheBlewish/Automated-AI-Web-Researcher-Ollama) …[logging]] [[estructurado]]… - (nota · dosisod/refurb) …técnicas - asyncio / funciones async - [[dataclasses]] - [pruebas] con [pytest] - [pruebas] con unittest  ## [[Errores]] comunes encontrados - [[except]]: [[sin]] [[tipo]] ([[oculta]] [[errores]…
