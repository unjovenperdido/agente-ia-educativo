# Manual aprendido por el agente

Resumen automático: el agente prioriza estrategias con pruebas reales, repite las que mejor funcionan y explora temas nuevos según su rendimiento.

Generado: 2026-12-19 15:08 UTC · Ciclo 99 · Repos estudiados: 99

## Reglas que se repiten (errores y correcciones)
- **correccion** (89 veces): Se creó un stub para 'aiohttp' y se reintentó: resultado fail.
- **desconocido** (44 veces): Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **complejidad** (33 veces): Función con complejidad ciclomática 107: difícil de probar y mantener.
- **dependencias** (29 veces): Falta el módulo 'bs4'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **seguridad_codigo** (19 veces): bandit encontró 1 problema(s) de severidad alta: 1020 problemas (alta 1, media 15, baja 1004); reglas: B101 ×1000, B108 ×14, B105 ×2
- **pruebas** (12 veces): Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).

## Estrategias de prueba (éxitos/intentos, ponderadas por fuerza)
- `import_smoke`: 67/97 (fuerza 0.7)
- `compileall`: 39/39 (fuerza 0.3)
- `import_smoke+stub`: 1/37 (fuerza 0.7)
- `pytest`: 4/35 (fuerza 1.0)
- `pytest+stub`: 0/29 (fuerza 1.0)
- `unittest`: 0/27 (fuerza 1.0)
- `unittest+stub`: 0/24 (fuerza 1.0)

## Temas más productivos
- python pytest (curiosidad): rendimiento 9.85 por búsqueda (1 búsquedas)
- python textual (curiosidad): rendimiento 9.80 por búsqueda (1 búsquedas)
- python utils (curiosidad): rendimiento 8.67 por búsqueda (1 búsquedas)
- python mypy (curiosidad): rendimiento 8.65 por búsqueda (1 búsquedas)
- python cli tool (semilla): rendimiento 7.27 por búsqueda (1 búsquedas)
- web scraping python (semilla): rendimiento 6.32 por búsqueda (1 búsquedas)
- python rich (curiosidad): rendimiento 6.04 por búsqueda (1 búsquedas)
- python typer (curiosidad): rendimiento 4.45 por búsqueda (1 búsquedas)

## Repos con mejor calidad medida
- nbQA-dev/nbQA: 99.6/100
- nikhilbadyal/docker-py-revanced: 99.5/100
- wemake-services/wemake-django-template: 96.6/100
- beartype/beartype: 94.8/100
- juftin/browsr: 91.1/100
