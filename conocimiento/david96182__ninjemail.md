# david96182/ninjemail

- Estrellas: 325 · Licencia: MIT · Puntuación: 54.47
- Calidad medida (docs, tipos, tests): 53.2/100

## Qué hace y cómo está hecho
Este repositorio tiene 25 archivos Python y 193 funciones. Patrones detectados: cliente HTTP con requests, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- cliente HTTP con requests
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 3 vez/veces
- except: sin tipo (oculta errores): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 90 avisos (más frecuentes: I001 ×20, LOG015 ×19, F401 ×12)
- **bandit**: 198 problemas (alta 0, media 3, baja 195); reglas: B101 ×126, B105 ×50, B106 ×10
- **radon**: 1 bloques complejos (rango C o peor); la peor: create_driver (ninjemail/utils/webdriver_utils.py) con 27
- **vulture**: 62 elementos sin usar (variable ×61, import ×1)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.5s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 27: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · Ge0rg3/requests-ip-rotator) …con click - [[cliente]] [[HTTP]] con [[requests]] - [[logging]] [[estructurado]] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [[argumento]] [[mutable]] por [[defecto]] ([[def]] f(x…
- (nota · eyeblech/cinecli) …[cliente]] [[HTTP]] con [[requests]] - [logging] [estructurado]  ## Errores comunes encontrados - [[argumento]] [[mutable]] por [[defecto]] ([[def]] f… - (nota · boppreh/keyboard) …[[HTTP]] con [[requests]], [pruebas] con [unittest]…
- (nota · absadiki/subsai) …con click - [cliente] [HTTP] con [requests] - [[logging]] [[estructurado]] - [[pruebas]] con [pytest] - [[pruebas]] con [[unittest]]  ## Errores comunes encontrados - [[argumento]] [[mutable]] por [[defecto]] ([[def]] f… - (nota…
