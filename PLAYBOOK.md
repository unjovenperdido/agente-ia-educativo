# Manual aprendido por el agente

Resumen automático: el agente prioriza estrategias con pruebas reales, repite las que mejor funcionan y explora temas nuevos según su rendimiento.

Generado: 2026-12-21 19:05 UTC · Ciclo 289 · Repos estudiados: 289

## Reglas que se repiten (errores y correcciones)
- **complejidad** (144 veces): Función con complejidad ciclomática 107: difícil de probar y mantener.
- **seguridad_codigo** (93 veces): bandit encontró 1 problema(s) de severidad alta: 1020 problemas (alta 1, media 15, baja 1004); reglas: B101 ×1000, B108 ×14, B105 ×2
- **correccion** (90 veces): Se creó un stub para 'aiohttp' y se reintentó: resultado fail.
- **desconocido** (77 veces): Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **dependencias** (65 veces): Falta el módulo 'blender_mcp.config'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **importacion** (34 veces): Un import falló: la versión de la librería no coincide con la que el repo espera.
- **pruebas** (26 veces): Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).
- **sin_pruebas** (20 veces): El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.
- **timeout** (5 veces): Superó 20.01s: probablemente un bucle infinito, espera de entrada del usuario o proceso demasiado lento.
- **sintaxis** (2 veces): Error de sintaxis: posible versión de Python distinta a la que espera el repo.

## Estrategias de prueba (éxitos/intentos, ponderadas por fuerza)
- `import_smoke`: 199/283 (fuerza 0.7)
- `compileall`: 100/104 (fuerza 0.3)
- `pytest`: 12/85 (fuerza 1.0)
- `unittest`: 2/72 (fuerza 1.0)
- `import_smoke+stub`: 2/71 (fuerza 0.7)
- `pytest+stub`: 0/34 (fuerza 1.0)
- `unittest+stub`: 0/31 (fuerza 1.0)

## Temas más productivos
- python textual (curiosidad): rendimiento 7.52 por búsqueda (2 búsquedas)
- python sqlalchemy (curiosidad): rendimiento 7.23 por búsqueda (3 búsquedas)
- python streamlit (curiosidad): rendimiento 6.93 por búsqueda (2 búsquedas)
- python cli tool (semilla): rendimiento 6.86 por búsqueda (4 búsquedas)
- python pytest (curiosidad): rendimiento 6.40 por búsqueda (4 búsquedas)
- web scraping python (semilla): rendimiento 6.32 por búsqueda (1 búsquedas)
- python selenium (curiosidad): rendimiento 6.11 por búsqueda (2 búsquedas)
- python rich (curiosidad): rendimiento 6.04 por búsqueda (1 búsquedas)

## Repos con mejor calidad medida
- a5chin/python-uv: 100.0/100
- tedivm/robs_awesome_python_template: 100.0/100
- nbQA-dev/nbQA: 99.6/100
- zobweyt/textcase: 99.6/100
- seapagan/fastapi-template: 99.6/100
