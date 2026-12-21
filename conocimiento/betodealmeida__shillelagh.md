# betodealmeida/shillelagh

- Estrellas: 463 · Licencia: MIT · Puntuación: 67.56
- Calidad medida (docs, tipos, tests): 90.0/100

## Qué hace y cómo está hecho
Este repositorio tiene 131 archivos Python y 1086 funciones. Patrones detectados: cliente HTTP con requests, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- cliente HTTP con requests
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- except: sin tipo (oculta errores): 1 vez/veces
- archivo con error de sintaxis: 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 637 avisos (más frecuentes: UP045 ×287, UP017 ×169, UP007 ×53)
- **bandit**: 1725 problemas (alta 0, media 56, baja 1669); reglas: B101 ×1609, B608 ×51, B105 ×47
- **radon**: 54 bloques complejos (rango C o peor); la peor: test_parse_number_pattern (tests/adapters/api/gsheets/parsing/number_test.py) con 32
- **vulture**: 26 elementos sin usar (variable ×26)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 32: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · zabbix/python-zabbix-utils) …[cliente]]] [[[HTTP]]] con [[[requests]]] - [[dataclasses]] - [[[logging]]] [[[estructurado]]] - [[pruebas]] con [pytest] - [[pruebas]] con [[unittest]]  ## Errores comunes encontrados - [[[except]]]: [[sin]]… - (nota · rishabhops… - (nota · rishabhops/CipherElite) …[[cliente]…
- (nota · ScrapeGraphAI/scrapecraft) …[requests]]]], [[[logging]]] [[[estructurado]]]… - (nota · dosisod/refurb) …técnicas - [asyncio] / [funciones] [async] - [[dataclasses]] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## [Errores] comunes encontrados - [[[except]]]: [[[sin]]] [[[tipo]]] ([[oculta]… 
- (nota · TheBlewish/Automated-AI-Web-Researcher-Ollama) …[cliente]]] [[[HTTP]]] con [[[requests]]], [[logging]] [[estructurado]]… - (nota · dosisod/refurb) …técnicas - asyncio / funciones async - [[dataclasses]] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## [Errores] comunes encontrados - [[except]…
