# amitt001/pygmy

- Estrellas: 729 · Licencia: MIT · Puntuación: 83.26
- Calidad medida (docs, tipos, tests): 49.1/100

## Qué hace y cómo está hecho
Este repositorio tiene 84 archivos Python y 238 funciones. Patrones detectados: cliente HTTP con requests, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- cliente HTTP con requests
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 255 avisos (más frecuentes: C408 ×70, I001 ×51, UP032 ×46)
- **bandit**: 94 problemas (alta 1, media 38, baja 55); reglas: B113 ×37, B101 ×22, B105 ×20
- **radon**: 5 bloques complejos (rango C o peor); la peor: link_auth (pygmyui/pygmy/views.py) con 15
- **vulture**: 19 elementos sin usar (variable ×14, import ×5)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (3.07s)
- `compileall` → **ok** (0.09s)
- `unittest` → **fail** (0.93s)
- `pytest` → **fail** (0.3s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 94 problemas (alta 1, media 38, baja 55); reglas: B113 ×37, B101 ×22, B105 ×20
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **pruebas**: Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.

## Recuerdos relacionados (de repos anteriores)
- (nota · Ge0rg3/requests-ip-rotator) …con click - [[cliente]] [[HTTP]] con [[requests]] - [[logging]] [[estructurado]] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [[argumento]] [[mutable]] por [[defecto]] ([[def]] f(x…
- (nota · eyeblech/cinecli) …[cliente]] [[HTTP]] con [[requests]] - [logging] [estructurado]  ## Errores comunes encontrados - [[argumento]] [[mutable]] por [[defecto]] ([[def]] f… - (nota · boppreh/keyboard) …[[HTTP]] con [[requests]], [pruebas] con [unittest]…
- (nota · absadiki/subsai) …con click - [cliente] [HTTP] con [requests] - [[logging]] [[estructurado]] - [[pruebas]] con [pytest] - [[pruebas]] con [[unittest]]  ## Errores comunes encontrados - [[argumento]] [[mutable]] por [[defecto]] ([[def]] f… - (nota…
