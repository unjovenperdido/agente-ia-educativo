# yinwang0/pysonar2

- Estrellas: 1426 · Licencia: Apache-2.0 · Puntuación: 59.3
- Calidad medida (docs, tipos, tests): 40.0/100

## Qué hace y cómo está hecho
Este repositorio tiene 20 archivos Python y 43 funciones. Patrones detectados: ninguno destacable.

## Patrones y técnicas
- (ninguno detectado)

## Errores comunes encontrados
- archivo con error de sintaxis: 23 vez/veces

## Herramientas de análisis estático
- **ruff**: 79 avisos (más frecuentes: invalid-syntax ×41, W605 ×15, SIM115 ×4)
- **bandit**: 0 problemas (alta 0, media 0, baja 0)
- **radon**: 3 bloques complejos (rango C o peor); la peor: find_end (src/main/resources/org/yinwang/pysonar/python/dump_python.py) con 64
- **vulture**: no disponible (salió con código 1: mp_python.py:90: SyntaxWarning: invalid escape sequence '\s'
  decl = re.findall('#.*coding\s*[:=]\s*[\w\d\-]+', prefix))

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 64: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · tdorssers/TeslaPy) …cliente HTTP con requests - logging estructurado  ## Errores comunes encontrados - [archivo] con [error] de [sintaxis]: 1 vez/veces  ## Herramientas de análisis estático - **ruff**: 89 avisos…
- (nota · tedivm/robs_awesome_python_template) …asyncio / funciones async.  ## Patrones y técnicas - asyncio / funciones async  ## Errores comunes encontrados - [archivo] con [error] de [sintaxis]: 17 vez/veces - except: sin tipo (oculta…
- (leccion · itamarst/crochet) [sintaxis]: [Error] de [sintaxis]: posible versión de Python distinta a la que espera el repo.
