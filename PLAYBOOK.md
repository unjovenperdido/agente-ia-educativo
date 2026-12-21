# Manual aprendido por el agente

Resumen automático: el agente prioriza estrategias con pruebas reales, repite las que mejor funcionan y explora temas nuevos según su rendimiento.

Generado: 2026-12-21 23:53 UTC · Ciclo 319 · Repos estudiados: 318

## Reglas que se repiten (errores y correcciones)
- **complejidad** (162 veces): Función con complejidad ciclomática 107: difícil de probar y mantener.
- **seguridad_codigo** (102 veces): bandit encontró 1 problema(s) de severidad alta: 1020 problemas (alta 1, media 15, baja 1004); reglas: B101 ×1000, B108 ×14, B105 ×2
- **correccion** (90 veces): Se creó un stub para 'aiohttp' y se reintentó: resultado fail.
- **desconocido** (78 veces): Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **dependencias** (67 veces): Falta el módulo 'blender_mcp.config'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **importacion** (34 veces): Un import falló: la versión de la librería no coincide con la que el repo espera.
- **pruebas** (26 veces): Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).
- **sin_pruebas** (21 veces): El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.
- **timeout** (5 veces): Superó 20.01s: probablemente un bucle infinito, espera de entrada del usuario o proceso demasiado lento.
- **sintaxis** (2 veces): Error de sintaxis: posible versión de Python distinta a la que espera el repo.

## Estrategias de prueba (éxitos/intentos, ponderadas por fuerza)
- `import_smoke`: 228/312 (fuerza 0.7)
- `compileall`: 103/107 (fuerza 0.3)
- `pytest`: 12/87 (fuerza 1.0)
- `unittest`: 2/74 (fuerza 1.0)
- `import_smoke+stub`: 2/71 (fuerza 0.7)
- `pytest+stub`: 0/35 (fuerza 1.0)
- `unittest+stub`: 0/31 (fuerza 1.0)

## Temas más productivos
- python cli tool (semilla): rendimiento 6.82 por búsqueda (6 búsquedas)
- python selenium (curiosidad): rendimiento 6.57 por búsqueda (2 búsquedas)
- python pytest (curiosidad): rendimiento 6.40 por búsqueda (4 búsquedas)
- python mypy (curiosidad): rendimiento 5.99 por búsqueda (2 búsquedas)
- python utils (curiosidad): rendimiento 5.72 por búsqueda (2 búsquedas)
- python _events (curiosidad): rendimiento 5.50 por búsqueda (1 búsquedas)
- python sqlalchemy (curiosidad): rendimiento 5.42 por búsqueda (4 búsquedas)
- python whisper (curiosidad): rendimiento 5.39 por búsqueda (1 búsquedas)

## Repos con mejor calidad medida
- a5chin/python-uv: 100.0/100
- tedivm/robs_awesome_python_template: 100.0/100
- nbQA-dev/nbQA: 99.6/100
- zobweyt/textcase: 99.6/100
- seapagan/fastapi-template: 99.6/100
