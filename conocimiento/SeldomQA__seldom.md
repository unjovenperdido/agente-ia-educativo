# SeldomQA/seldom

- Estrellas: 853 · Licencia: Apache-2.0 · Puntuación: 62.98
- Calidad medida (docs, tipos, tests): 75.8/100

## Qué hace y cómo está hecho
Este repositorio tiene 145 archivos Python y 870 funciones. Patrones detectados: asyncio / funciones async, cliente HTTP con requests, logging estructurado, pruebas con unittest.

## Patrones y técnicas
- asyncio / funciones async
- cliente HTTP con requests
- logging estructurado
- pruebas con unittest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 3 vez/veces
- uso de eval/exec (riesgo de seguridad): 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 423 avisos (más frecuentes: RUF013 ×119, I001 ×67, F401 ×30)
- **bandit**: 103 problemas (alta 16, media 25, baja 62); reglas: B311 ×45, B608 ×16, B105 ×7
- **radon**: 12 bloques complejos (rango C o peor); la peor: main (seldom/cli.py) con 46
- **vulture**: 1 elementos sin usar (variable ×1)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.52s)
- `compileall` → **ok** (0.16s)
- `unittest` → **fail** (0.53s)
- `pytest` → **fail** (0.74s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 16 problema(s) de severidad alta: 103 problemas (alta 16, media 25, baja 62); reglas: B311 ×45, B608 ×16, B105 ×7
- **complejidad**: Función con complejidad ciclomática 46: difícil de probar y mantener.
- **dependencias**: Falta el módulo 'genson'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **dependencias**: Falta el módulo 'genson'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **dependencias**: Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements).

## Recuerdos relacionados (de repos anteriores)
- (nota · Ge0rg3/requests-ip-rotator) …[cliente]]] [[[HTTP]]] con [[[requests]]] - [[[logging]]] [[[estructurado]]] - [pruebas] con pytest - [pruebas] con [unittest]  ## [Errores] comunes encontrados - [[argumento]] [[mutable]] por [defecto]… - (nota · alirezamika/autoscraper) …[[[requests]]]], [dataclasses…
- (nota · absadiki/subsai) …[logging]]… - (nota · pndurette/gTTS) …[CLI] con click - [cliente] [HTTP] con [requests] - [[logging]] [[estructurado]] - [[pruebas]] con pytest - [[pruebas]] con [[unittest]]  ## Errores comunes encontrados - [[argumento]] [[mutable]…
- (nota · assertpy/assertpy) …CLI con argparse, [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], dataclasses, [logging] [estructurado], [pruebas] con pytest, [pruebas] con [unittest].  ## Patrones y técnicas - CLI con…
