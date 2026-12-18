# nbQA-dev/nbQA

- Estrellas: 1211 · Licencia: MIT · Puntuación: 78.88
- Calidad medida (docs, tipos, tests): 99.6/100

## Qué hace y cómo está hecho
Este repositorio tiene 69 archivos Python y 214 funciones. Patrones detectados: CLI con argparse, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- except: sin tipo (oculta errores): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 117 avisos (más frecuentes: RUF010 ×26, F401 ×21, I001 ×20)
- **bandit**: 229 problemas (alta 0, media 2, baja 227); reglas: B101 ×212, B404 ×6, B603 ×6
- **radon**: 8 bloques complejos (rango C o peor); la peor: _should_ignore_code_cell (nbqa/save_code_source.py) con 15
- **vulture**: 8 elementos sin usar (import ×8)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · dosisod/refurb) …[pytest], [pruebas] con [unittest].  ## Patrones y técnicas - asyncio / funciones async - dataclasses - [pruebas] con [pytest] - [pruebas] con [unittest]  ## [Errores] comunes encontrados - [except]: [sin] [tipo] ([oculta]…
- (nota · pndurette/gTTS) …[pruebas] con [pytest] - [pruebas] con [unittest]  ## [Errores] comunes encontrados - argumento mutable por defecto (def f(x=[])): 1 vez/veces - [except]: [sin] [tipo] ([oculta] [errores]…
- (nota · TheBlewish/Automated-AI-Web-Researcher-Ollama) …técnicas - asyncio / funciones async - [dataclasses] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## [[Errores]] comunes encontrados - [[except]]: [[sin]] [[tipo]] ([[oculta]] [[errores]]): 3 vez/veces  ## Experimentos (prueba… 
