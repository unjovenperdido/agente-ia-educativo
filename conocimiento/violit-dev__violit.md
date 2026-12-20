# violit-dev/violit

- Estrellas: 478 · Licencia: MIT · Puntuación: 70.47
- Calidad medida (docs, tipos, tests): 43.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 53 archivos Python y 1129 funciones. Patrones detectados: CLI con argparse, asyncio / funciones async, dataclasses, logging estructurado.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- logging estructurado

## Errores comunes encontrados
- except: sin tipo (oculta errores): 4 vez/veces

## Herramientas de análisis estático
- **ruff**: 761 avisos (más frecuentes: UP045 ×204, UP006 ×97, I001 ×75)
- **bandit**: 49 problemas (alta 9, media 14, baja 26); reglas: B110 ×17, B324 ×9, B310 ×8
- **radon**: 52 bloques complejos (rango C o peor); la peor: _apply_agent_event (src/violit/widgets/chat_widgets.py) con 48
- **vulture**: 7 elementos sin usar (variable ×7)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.02s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 9 problema(s) de severidad alta: 49 problemas (alta 9, media 14, baja 26); reglas: B110 ×17, B324 ×9, B310 ×8
- **complejidad**: Función con complejidad ciclomática 48: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · mezbaul-h/june) …[estructurado]]].  ## Patrones y técnicas - [[CLI]] con [argparse] - [[[asyncio]]] / [[[funciones]]] [[[async]]] - [cliente] [HTTP] con [requests] - [dataclasses] - [[[logging]]] [[[estructurado]]]  ## [Errores] comunes encontrados - [[[except]]]: [[[sin]]] [[[tipo]]] ([[[oculta]…
- (nota · ScrapeGraphAI/scrapecraft) …[estructurado]].  ## Patrones y técnicas - [CLI] con [argparse] - [[asyncio]] / [[funciones]] [[async]] - [cliente] [HTTP] con [requests] - [dataclasses] - [[logging]] [[estructurado]]  ## Errores comunes encontrados - [[except]]: [[sin]] [[tipo]] ([[oculta]…
- (nota · Matteo842/SaveState) …[estructurado]]].  ## Patrones y técnicas - [[CLI]] con [[argparse]] - [[asyncio]] / [[funciones]] [[async]] - [[cliente]] [[HTTP]] con [[requests]] - [[dataclasses]] - [[[logging]]] [[[estructurado]]]  ## Errores comunes encontrados - [[[except]]]: [[[sin]]] [[[tipo]]] ([[[oculta]…
