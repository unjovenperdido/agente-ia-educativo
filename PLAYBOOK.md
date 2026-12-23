# Manual aprendido por el agente

Resumen automático: el agente prioriza estrategias con pruebas reales, repite las que mejor funcionan y explora temas nuevos según su rendimiento.

Generado: 2026-12-23 17:41 UTC · Ciclo 359 · Repos estudiados: 357

## Reglas que se repiten (errores y correcciones)
- **complejidad** (188 veces): Función con complejidad ciclomática 107: difícil de probar y mantener.
- **seguridad_codigo** (114 veces): bandit encontró 1 problema(s) de severidad alta: 1020 problemas (alta 1, media 15, baja 1004); reglas: B101 ×1000, B108 ×14, B105 ×2
- **correccion** (90 veces): Se creó un stub para 'aiohttp' y se reintentó: resultado fail.
- **desconocido** (89 veces): Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **dependencias** (71 veces): Falta el módulo 'PIL'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **importacion** (46 veces): Un import falló: la versión de la librería no coincide con la que el repo espera.
- **pruebas** (31 veces): Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).
- **sin_pruebas** (24 veces): El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.
- **timeout** (5 veces): Superó 20.01s: probablemente un bucle infinito, espera de entrada del usuario o proceso demasiado lento.
- **sintaxis** (3 veces): Error de sintaxis: posible versión de Python distinta a la que espera el repo.

## Estrategias de prueba (éxitos/intentos, ponderadas por fuerza)
- `import_smoke`: 253/350 (fuerza 0.7)
- `compileall`: 113/120 (fuerza 0.3)
- `pytest`: 15/98 (fuerza 1.0)
- `unittest`: 2/86 (fuerza 1.0)
- `import_smoke+stub`: 2/83 (fuerza 0.7)
- `pytest+stub`: 0/37 (fuerza 1.0)
- `unittest+stub`: 0/34 (fuerza 1.0)

## Temas más productivos
- python cli tool (semilla): rendimiento 5.85 por búsqueda (7 búsquedas)
- python sqlalchemy (curiosidad): rendimiento 5.42 por búsqueda (4 búsquedas)
- python pytest (curiosidad): rendimiento 5.12 por búsqueda (5 búsquedas)
- python selenium (curiosidad): rendimiento 5.10 por búsqueda (4 búsquedas)
- python textual (curiosidad): rendimiento 5.02 por búsqueda (3 búsquedas)
- python streamlit (curiosidad): rendimiento 4.91 por búsqueda (3 búsquedas)
- python whisper (curiosidad): rendimiento 4.63 por búsqueda (3 búsquedas)
- python rich (curiosidad): rendimiento 4.60 por búsqueda (3 búsquedas)

## Repos con mejor calidad medida
- a5chin/python-uv: 100.0/100
- tedivm/robs_awesome_python_template: 100.0/100
- nbQA-dev/nbQA: 99.6/100
- zobweyt/textcase: 99.6/100
- seapagan/fastapi-template: 99.6/100
