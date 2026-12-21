# Manual aprendido por el agente

Resumen automático: el agente prioriza estrategias con pruebas reales, repite las que mejor funcionan y explora temas nuevos según su rendimiento.

Generado: 2026-12-21 02:12 UTC · Ciclo 209 · Repos estudiados: 209

## Reglas que se repiten (errores y correcciones)
- **complejidad** (98 veces): Función con complejidad ciclomática 107: difícil de probar y mantener.
- **correccion** (90 veces): Se creó un stub para 'aiohttp' y se reintentó: resultado fail.
- **desconocido** (65 veces): Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **seguridad_codigo** (63 veces): bandit encontró 1 problema(s) de severidad alta: 1020 problemas (alta 1, media 15, baja 1004); reglas: B101 ×1000, B108 ×14, B105 ×2
- **dependencias** (53 veces): Falta el módulo 'blender_mcp.config'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **pruebas** (23 veces): Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).
- **importacion** (20 veces): Un import falló: la versión de la librería no coincide con la que el repo espera.
- **sin_pruebas** (14 veces): El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.

## Estrategias de prueba (éxitos/intentos, ponderadas por fuerza)
- `import_smoke`: 143/205 (fuerza 0.7)
- `compileall`: 73/76 (fuerza 0.3)
- `pytest`: 9/67 (fuerza 1.0)
- `unittest`: 1/57 (fuerza 1.0)
- `import_smoke+stub`: 2/53 (fuerza 0.7)
- `pytest+stub`: 0/34 (fuerza 1.0)
- `unittest+stub`: 0/29 (fuerza 1.0)

## Temas más productivos
- python pytest (curiosidad): rendimiento 9.18 por búsqueda (2 búsquedas)
- python mypy (curiosidad): rendimiento 8.65 por búsqueda (1 búsquedas)
- python textual (curiosidad): rendimiento 7.52 por búsqueda (2 búsquedas)
- python cli tool (semilla): rendimiento 7.27 por búsqueda (1 búsquedas)
- python sqlalchemy (curiosidad): rendimiento 7.26 por búsqueda (1 búsquedas)
- python selenium (curiosidad): rendimiento 7.22 por búsqueda (1 búsquedas)
- web scraping python (semilla): rendimiento 6.32 por búsqueda (1 búsquedas)
- python streamlit (curiosidad): rendimiento 6.11 por búsqueda (2 búsquedas)

## Repos con mejor calidad medida
- a5chin/python-uv: 100.0/100
- nbQA-dev/nbQA: 99.6/100
- nikhilbadyal/docker-py-revanced: 99.5/100
- ebellocchia/bip_utils: 98.7/100
- wemake-services/wemake-django-template: 96.6/100
