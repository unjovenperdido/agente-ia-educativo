# AlexMathew/scrapple

- Estrellas: 506 · Licencia: MIT · Puntuación: 50.71
- Calidad medida (docs, tipos, tests): 52.7/100

## Qué hace y cómo está hecho
Este repositorio tiene 25 archivos Python y 52 funciones. Patrones detectados: cliente HTTP con requests.

## Patrones y técnicas
- cliente HTTP con requests

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 5 vez/veces

## Herramientas de análisis estático
- **ruff**: 123 avisos (más frecuentes: TRY002 ×19, UP025 ×12, UP010 ×11)
- **bandit**: 5 problemas (alta 0, media 1, baja 4); reglas: B311 ×1, B113 ×1, B404 ×1
- **radon**: 4 bloques complejos (rango C o peor); la peor: run (scrapple/commands/run.py) con 20
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 20: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · eyeblech/cinecli) …[cliente] [HTTP] con [requests].  ## Patrones y técnicas - [cliente] [HTTP] con [requests]  ## Errores comunes encontrados - [argumento] [mutable] por [defecto] ([def] f(x=[])): 2 vez/veces…
- (nota · david96182/ninjemail) …[argumento]]] [[[mutable]]] por [[[defecto]]] ([[[def]]] f(x… - (nota · eyeblech/cinecli) …[[cliente]]] [[[HTTP]]] con [[[requests]]] - [logging] [estructurado]  ## Errores comunes encontrados - [[[argumento]]] [[[mutable]]] por [[[defecto]]] ([[[def]…
- (nota · Ge0rg3/requests-ip-rotator) …[cliente] [HTTP] con [requests], logging estructurado.  ## Patrones y técnicas - [cliente] [HTTP] con [requests] - logging estructurado  ## Errores comunes encontrados - [argumento] [mutable] por [defecto] ([def] f…
