# ScrapeGraphAI/scrapecraft

- Estrellas: 735 · Licencia: MIT · Puntuación: 55.68
- Calidad medida (docs, tipos, tests): 69.8/100

## Qué hace y cómo está hecho
Este repositorio tiene 39 archivos Python y 257 funciones. Patrones detectados: asyncio / funciones async, cliente HTTP con requests, logging estructurado.

## Patrones y técnicas
- asyncio / funciones async
- cliente HTTP con requests
- logging estructurado

## Errores comunes encontrados
- except: sin tipo (oculta errores): 6 vez/veces

## Herramientas de análisis estático
- **ruff**: 682 avisos (más frecuentes: UP006 ×254, F401 ×73, UP045 ×70)
- **bandit**: 8 problemas (alta 0, media 0, baja 8); reglas: B110 ×6, B105 ×1, B404 ×1
- **radon**: 24 bloques complejos (rango C o peor); la peor: validate_urls (backend/app/agents/langgraph_agent.py) con 22
- **vulture**: 23 elementos sin usar (import ×21, variable ×2)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 22: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · context-machine-lab/sleepless-agent) …[estructurado].  ## Patrones y técnicas - CLI con argparse - [asyncio] / [funciones] [async] - [cliente] [HTTP] con [requests] - dataclasses - [logging] [estructurado]  ## Errores comunes encontrados - [except]: [sin] [tipo] ([oculta]…
- (nota · rishabhops/CipherElite) …[requests], dataclasses, [logging] [estructurado].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - [cliente] [HTTP] con [requests] - dataclasses - [logging] [estructurado]  ## Errores comunes encontrados - [except]: [sin] [tipo] ([oculta]…
- (nota · TheBlewish/Automated-AI-Web-Researcher-Ollama) …[requests]]], [[logging]] [[estructurado]]… - (nota · dosisod/refurb) …técnicas - [asyncio] / [funciones] [async] - [dataclasses] - pruebas con pytest - pruebas con unittest  ## [Errores] comunes encontrados - [[except]]: [[sin]] [[tipo]] ([[oculta]…
