# Manual aprendido por el agente

El agente ha aprendido que la mayoría de los errores provienen de complejidad ciclomática alta y problemas de seguridad detectados por Bandit.  
Ha descubierto que la falta de dependencias y versiones incompatibles de librerías son causas frecuentes de fallos, y que usar stubs no siempre resuelve los problemas.  
Ha identificado que las pruebas con `pytest` son las más efectivas, aunque su cobertura sigue siendo baja, y que los repos con alta calidad suelen tener buenas prácticas de testing y documentación.  
Finalmente, ha visto que los temas más productivos son frameworks web como Flask y FastAPI, así como herramientas de línea de comandos y testing, lo que indica áreas donde su rendimiento es mayor.

Generado: 2027-01-01 17:31 UTC · Ciclo 539 · Repos estudiados: 506

## Reglas que se repiten (errores y correcciones)
- **complejidad** (314 veces): Función con complejidad ciclomática 102: difícil de probar y mantener.
- **seguridad_codigo** (173 veces): bandit encontró 1 problema(s) de severidad alta: 1020 problemas (alta 1, media 15, baja 1004); reglas: B101 ×1000, B108 ×14, B105 ×2
- **desconocido** (93 veces): Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **correccion** (90 veces): Se creó un stub para 'aiohttp' y se reintentó: resultado fail.
- **dependencias** (85 veces): Falta el módulo 'PIL'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **importacion** (60 veces): Un import falló: la versión de la librería no coincide con la que el repo espera.
- **pruebas** (35 veces): Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).
- **sin_pruebas** (27 veces): El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.
- **sintaxis** (6 veces): Error de sintaxis: posible versión de Python distinta a la que espera el repo.
- **timeout** (5 veces): Superó 20.01s: probablemente un bucle infinito, espera de entrada del usuario o proceso demasiado lento.

## Estrategias de prueba (éxitos/intentos, ponderadas por fuerza)
- `import_smoke`: 388/498 (fuerza 0.7)
- `compileall`: 131/140 (fuerza 0.3)
- `pytest`: 17/113 (fuerza 1.0)
- `unittest`: 2/100 (fuerza 1.0)
- `import_smoke+stub`: 2/96 (fuerza 0.7)
- `pytest+stub`: 0/40 (fuerza 1.0)
- `unittest+stub`: 0/35 (fuerza 1.0)

## Temas más productivos
- python flask (semilla): rendimiento 5.66 por búsqueda (1 búsquedas)
- python mcp (curiosidad): rendimiento 3.92 por búsqueda (16 búsquedas)
- python cli tool (semilla): rendimiento 3.72 por búsqueda (11 búsquedas)
- python typer (curiosidad): rendimiento 3.60 por búsqueda (11 búsquedas)
- python selenium (curiosidad): rendimiento 3.40 por búsqueda (6 búsquedas)
- python pytest (curiosidad): rendimiento 3.20 por búsqueda (8 búsquedas)
- python fastapi (semilla): rendimiento 3.14 por búsqueda (1 búsquedas)
- python sqlalchemy (curiosidad): rendimiento 3.10 por búsqueda (7 búsquedas)

## Repos con mejor calidad medida
- a5chin/python-uv: 100.0/100
- tedivm/robs_awesome_python_template: 100.0/100
- nbQA-dev/nbQA: 99.6/100
- zobweyt/textcase: 99.6/100
- seapagan/fastapi-template: 99.6/100
