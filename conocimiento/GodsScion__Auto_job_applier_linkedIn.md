# GodsScion/Auto_job_applier_linkedIn

- Estrellas: 3090 · Licencia: MIT · Puntuación: 71.55
- Calidad medida (docs, tipos, tests): 59.1/100

## Qué hace y cómo está hecho
Este repositorio tiene 29 archivos Python y 406 funciones. Patrones detectados: logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- except: sin tipo (oculta errores): 7 vez/veces
- argumento mutable por defecto (def f(x=[])): 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 188 avisos (más frecuentes: BLE001 ×59, I001 ×30, UP031 ×14)
- **bandit**: 396 problemas (alta 0, media 2, baja 394); reglas: B101 ×364, B110 ×9, B311 ×6
- **radon**: 12 bloques complejos (rango C o peor); la peor: answer_questions (runAiBot.py) con 108
- **vulture**: 15 elementos sin usar (variable ×15)

## Experimentos (prueba y error)
- `compileall` → **ok** (0.1s)
- `import_smoke` → **fail** (0.2s)
- `import_smoke+stub` → **fail** (4.17s)
- `pytest` → **ok** (3.18s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 108: difícil de probar y mantener.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.
- **exito**: La estrategia 'pytest' pasó (fuerza 1.0).

## Recuerdos relacionados (de repos anteriores)
- (nota · IlyaSkriblovsky/txredisapi) …nbQA) …[[Errores]]] comunes encontrados - [[[except]]]: [[[sin]]] [[[tipo]]] ([[[oculta]]]… - (nota · pndurette/gTTS) …[[[pruebas]]] con [[pytest]] - [[[pruebas]]] con [[[unittest]]]  ## [[[Errores]]] comunes encontrados - [[argumento]] [[mutable]] por [defecto…
- (nota · nbQA-dev/nbQA) …[pruebas]] con [[unittest]]  ## [[Errores]] comunes encontrados - [[except]]: [[sin]] [[tipo]] ([[oculta]]… - (nota · pndurette/gTTS) …[[pruebas]] con [[pytest]] - [[pruebas]] con [[unittest]]  ## [[Errores]] comunes encontrados - [argumento] [mutable]…
- (nota · flaggo/pydu) …[pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## [Errores] comunes encontrados - [except]: [sin] [tipo] ([oculta]…
