# Manual aprendido por el agente

Resumen automático: el agente prioriza estrategias con pruebas reales, repite las que mejor funcionan y explora temas nuevos según su rendimiento.

Generado: 2026-12-28 20:44 UTC · Ciclo 459 · Repos estudiados: 453

## Reglas que se repiten (errores y correcciones)
- **complejidad** (273 veces): Función con complejidad ciclomática 102: difícil de probar y mantener.
- **seguridad_codigo** (160 veces): bandit encontró 1 problema(s) de severidad alta: 1020 problemas (alta 1, media 15, baja 1004); reglas: B101 ×1000, B108 ×14, B105 ×2
- **desconocido** (90 veces): Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **correccion** (90 veces): Se creó un stub para 'aiohttp' y se reintentó: resultado fail.
- **dependencias** (77 veces): Falta el módulo 'PIL'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **importacion** (54 veces): Un import falló: la versión de la librería no coincide con la que el repo espera.
- **pruebas** (33 veces): Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).
- **sin_pruebas** (26 veces): El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.
- **sintaxis** (6 veces): Error de sintaxis: posible versión de Python distinta a la que espera el repo.
- **timeout** (5 veces): Superó 20.01s: probablemente un bucle infinito, espera de entrada del usuario o proceso demasiado lento.

## Estrategias de prueba (éxitos/intentos, ponderadas por fuerza)
- `import_smoke`: 341/445 (fuerza 0.7)
- `compileall`: 125/134 (fuerza 0.3)
- `pytest`: 17/106 (fuerza 1.0)
- `unittest`: 2/93 (fuerza 1.0)
- `import_smoke+stub`: 2/92 (fuerza 0.7)
- `pytest+stub`: 0/39 (fuerza 1.0)
- `unittest+stub`: 0/35 (fuerza 1.0)

## Temas más productivos
- python mcp (curiosidad): rendimiento 5.23 por búsqueda (12 búsquedas)
- python cli tool (semilla): rendimiento 5.12 por búsqueda (8 búsquedas)
- python sqlalchemy (curiosidad): rendimiento 4.34 por búsqueda (5 búsquedas)
- python typer (curiosidad): rendimiento 4.32 por búsqueda (3 búsquedas)
- python pytest (curiosidad): rendimiento 4.27 por búsqueda (6 búsquedas)
- python selenium (curiosidad): rendimiento 4.08 por búsqueda (5 búsquedas)
- python mypy (curiosidad): rendimiento 3.99 por búsqueda (3 búsquedas)
- python utils (curiosidad): rendimiento 3.81 por búsqueda (3 búsquedas)

## Repos con mejor calidad medida
- a5chin/python-uv: 100.0/100
- tedivm/robs_awesome_python_template: 100.0/100
- nbQA-dev/nbQA: 99.6/100
- zobweyt/textcase: 99.6/100
- seapagan/fastapi-template: 99.6/100
