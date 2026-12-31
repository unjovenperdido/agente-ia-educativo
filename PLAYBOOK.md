# Manual aprendido por el agente

El agente ha aprendido a identificar y clasificar errores comunes en repositorios Python, como complejidad ciclomática, problemas de seguridad y dependencias faltantes. Ha desarrollado estrategias de prueba efectivas, priorizando `import_smoke` y `compileall`, y ha aprendido a usar stubs cuando las dependencias externas no están disponibles. Además, ha descubierto que ciertos temas (por ejemplo, `python mcp`, `python cli tool` y `python typer`) generan mayor rendimiento en las búsquedas, lo que indica áreas de mayor productividad. Finalmente, ha identificado repositorios de alta calidad, como `python-uv` y `robs_awesome_python_template`, como ejemplos de buenas prácticas que pueden servir de referencia.

Generado: 2026-12-31 23:03 UTC · Ciclo 519 · Repos estudiados: 489

## Reglas que se repiten (errores y correcciones)
- **complejidad** (298 veces): Función con complejidad ciclomática 102: difícil de probar y mantener.
- **seguridad_codigo** (165 veces): bandit encontró 1 problema(s) de severidad alta: 1020 problemas (alta 1, media 15, baja 1004); reglas: B101 ×1000, B108 ×14, B105 ×2
- **desconocido** (93 veces): Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **correccion** (90 veces): Se creó un stub para 'aiohttp' y se reintentó: resultado fail.
- **dependencias** (79 veces): Falta el módulo 'PIL'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **importacion** (56 veces): Un import falló: la versión de la librería no coincide con la que el repo espera.
- **pruebas** (35 veces): Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).
- **sin_pruebas** (26 veces): El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.
- **sintaxis** (6 veces): Error de sintaxis: posible versión de Python distinta a la que espera el repo.
- **timeout** (5 veces): Superó 20.01s: probablemente un bucle infinito, espera de entrada del usuario o proceso demasiado lento.

## Estrategias de prueba (éxitos/intentos, ponderadas por fuerza)
- `import_smoke`: 374/481 (fuerza 0.7)
- `compileall`: 128/137 (fuerza 0.3)
- `pytest`: 17/109 (fuerza 1.0)
- `unittest`: 2/96 (fuerza 1.0)
- `import_smoke+stub`: 2/94 (fuerza 0.7)
- `pytest+stub`: 0/39 (fuerza 1.0)
- `unittest+stub`: 0/35 (fuerza 1.0)

## Temas más productivos
- python mcp (curiosidad): rendimiento 3.92 por búsqueda (16 búsquedas)
- python cli tool (semilla): rendimiento 3.72 por búsqueda (11 búsquedas)
- python typer (curiosidad): rendimiento 3.60 por búsqueda (11 búsquedas)
- python selenium (curiosidad): rendimiento 3.40 por búsqueda (6 búsquedas)
- python pytest (curiosidad): rendimiento 3.20 por búsqueda (8 búsquedas)
- python sqlalchemy (curiosidad): rendimiento 3.10 por búsqueda (7 búsquedas)
- python click (curiosidad): rendimiento 3.02 por búsqueda (3 búsquedas)
- python textual (curiosidad): rendimiento 3.01 por búsqueda (5 búsquedas)

## Repos con mejor calidad medida
- a5chin/python-uv: 100.0/100
- tedivm/robs_awesome_python_template: 100.0/100
- nbQA-dev/nbQA: 99.6/100
- zobweyt/textcase: 99.6/100
- seapagan/fastapi-template: 99.6/100
