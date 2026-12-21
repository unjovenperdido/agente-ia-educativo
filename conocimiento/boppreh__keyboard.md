# boppreh/keyboard

- Estrellas: 3971 · Licencia: MIT · Puntuación: 63.96
- Calidad medida (docs, tipos, tests): 26.7/100

## Qué hace y cómo está hecho
Este repositorio tiene 26 archivos Python y 396 funciones. Patrones detectados: cliente HTTP con requests, pruebas con unittest.

## Patrones y técnicas
- cliente HTTP con requests
- pruebas con unittest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 2 vez/veces
- except: sin tipo (oculta errores): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 223 avisos (más frecuentes: I001 ×44, F401 ×35, UP032 ×18)
- **bandit**: 45 problemas (alta 2, media 2, baja 41); reglas: B607 ×15, B603 ×12, B101 ×6
- **radon**: 10 bloques complejos (rango C o peor); la peor: direct_callback (keyboard/__init__.py) con 22
- **vulture**: 10 elementos sin usar (import ×6, variable ×4)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.07s)
- `import_smoke+stub` → **fail** (0.09s)
- `compileall` → **ok** (0.09s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 2 problema(s) de severidad alta: 45 problemas (alta 2, media 2, baja 41); reglas: B607 ×15, B603 ×12, B101 ×6
- **complejidad**: Función con complejidad ciclomática 22: difícil de probar y mantener.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).

## Recuerdos relacionados (de repos anteriores)
- (nota · Ge0rg3/requests-ip-rotator) …con click - [[cliente]] [[HTTP]] con [[requests]] - [logging] [estructurado] - [pruebas] con pytest - [pruebas] con [unittest]  ## Errores comunes encontrados - [[argumento]] [[mutable]] por [[defecto]] ([[def]] f(x…
- (nota · absadiki/subsai) …con click - [cliente] [HTTP] con [requests] - [logging] [estructurado] - [[pruebas]] con pytest - [[pruebas]] con [[unittest]]  ## Errores comunes encontrados - [[argumento]] [[mutable]] por [[defecto]] ([[def]] f… - (nota…
- (nota · IlyaSkriblovsky/txredisapi) …[unittest].  ## Patrones y técnicas - [pruebas] con [unittest]  ## Errores comunes encontrados - [argumento] [mutable] por [defecto] ([def] f(x=[])): 5 vez/veces - [except]: [sin] [tipo] (oculta…
