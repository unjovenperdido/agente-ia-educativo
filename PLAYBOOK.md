# Manual aprendido por el agente

Resumen automático: el agente prioriza estrategias con pruebas reales, repite las que mejor funcionan y explora temas nuevos según su rendimiento.

Generado: 2026-12-18 15:56 UTC · Ciclo 79 · Repos estudiados: 79

## Reglas que se repiten (errores y correcciones)
- **correccion** (89 veces): Se creó un stub para 'aiohttp' y se reintentó: resultado fail.
- **desconocido** (38 veces): Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **dependencias** (29 veces): Falta el módulo 'bs4'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **complejidad** (22 veces): Función con complejidad ciclomática 107: difícil de probar y mantener.
- **seguridad_codigo** (11 veces): bandit encontró 1 problema(s) de severidad alta: 1020 problemas (alta 1, media 15, baja 1004); reglas: B101 ×1000, B108 ×14, B105 ×2
- **pruebas** (10 veces): Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).

## Estrategias de prueba (éxitos/intentos, ponderadas por fuerza)
- `import_smoke`: 52/79 (fuerza 0.7)
- `import_smoke+stub`: 1/37 (fuerza 0.7)
- `compileall`: 36/36 (fuerza 0.3)
- `pytest+stub`: 0/29 (fuerza 1.0)
- `pytest`: 1/29 (fuerza 1.0)
- `unittest`: 0/25 (fuerza 1.0)
- `unittest+stub`: 0/24 (fuerza 1.0)

## Temas más productivos
- python pytest (curiosidad): rendimiento 9.85 por búsqueda (1 búsquedas)
- python textual (curiosidad): rendimiento 9.80 por búsqueda (1 búsquedas)
- python mypy (curiosidad): rendimiento 8.65 por búsqueda (1 búsquedas)
- python cli tool (semilla): rendimiento 7.27 por búsqueda (1 búsquedas)
- web scraping python (semilla): rendimiento 6.32 por búsqueda (1 búsquedas)
- python typer (curiosidad): rendimiento 3.71 por búsqueda (1 búsquedas)
- task automation python (semilla): rendimiento 3.48 por búsqueda (1 búsquedas)
- python tox (curiosidad): rendimiento 1.72 por búsqueda (1 búsquedas)

## Repos con mejor calidad medida
- nbQA-dev/nbQA: 99.6/100
- wemake-services/wemake-django-template: 96.6/100
- beartype/beartype: 94.8/100
- juftin/browsr: 91.1/100
- alexpovel/ancv: 87.2/100
