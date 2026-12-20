# Manual aprendido por el agente

Resumen automático: el agente prioriza estrategias con pruebas reales, repite las que mejor funcionan y explora temas nuevos según su rendimiento.

Generado: 2026-12-20 15:23 UTC · Ciclo 119 · Repos estudiados: 119

## Reglas que se repiten (errores y correcciones)
- **correccion** (90 veces): Se creó un stub para 'aiohttp' y se reintentó: resultado fail.
- **desconocido** (48 veces): Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **complejidad** (44 veces): Función con complejidad ciclomática 107: difícil de probar y mantener.
- **dependencias** (41 veces): Falta el módulo 'blender_mcp.config'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **seguridad_codigo** (31 veces): bandit encontró 1 problema(s) de severidad alta: 1020 problemas (alta 1, media 15, baja 1004); reglas: B101 ×1000, B108 ×14, B105 ×2
- **pruebas** (13 veces): Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).
- **importacion** (8 veces): Un import falló: la versión de la librería no coincide con la que el repo espera.
- **sin_pruebas** (3 veces): El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.

## Estrategias de prueba (éxitos/intentos, ponderadas por fuerza)
- `import_smoke`: 76/116 (fuerza 0.7)
- `compileall`: 47/48 (fuerza 0.3)
- `import_smoke+stub`: 2/45 (fuerza 0.7)
- `pytest`: 4/43 (fuerza 1.0)
- `unittest`: 1/38 (fuerza 1.0)
- `pytest+stub`: 0/29 (fuerza 1.0)
- `unittest+stub`: 0/26 (fuerza 1.0)

## Temas más productivos
- python utils (curiosidad): rendimiento 11.43 por búsqueda (1 búsquedas)
- python pytest (curiosidad): rendimiento 9.85 por búsqueda (1 búsquedas)
- python textual (curiosidad): rendimiento 9.80 por búsqueda (1 búsquedas)
- python mypy (curiosidad): rendimiento 8.65 por búsqueda (1 búsquedas)
- python cli tool (semilla): rendimiento 7.27 por búsqueda (1 búsquedas)
- web scraping python (semilla): rendimiento 6.32 por búsqueda (1 búsquedas)
- python rich (curiosidad): rendimiento 6.04 por búsqueda (1 búsquedas)
- python typer (curiosidad): rendimiento 4.45 por búsqueda (1 búsquedas)

## Repos con mejor calidad medida
- nbQA-dev/nbQA: 99.6/100
- nikhilbadyal/docker-py-revanced: 99.5/100
- ebellocchia/bip_utils: 98.7/100
- wemake-services/wemake-django-template: 96.6/100
- beartype/beartype: 94.8/100
