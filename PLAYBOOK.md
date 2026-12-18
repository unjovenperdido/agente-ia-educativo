# Manual aprendido por el agente

Resumen automático: el agente prioriza estrategias con pruebas reales, repite las que mejor funcionan y explora temas nuevos según su rendimiento.

Generado: 2026-12-18 04:51 UTC · Ciclo 59 · Repos estudiados: 59

## Reglas que se repiten (errores y correcciones)
- **correccion** (88 veces): Se creó un stub para 'aiohttp' y se reintentó: resultado fail.
- **desconocido** (37 veces): Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **dependencias** (29 veces): Falta el módulo 'bs4'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **pruebas** (10 veces): Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).
- **complejidad** (7 veces): Función con complejidad ciclomática 21: difícil de probar y mantener.
- **seguridad_codigo** (3 veces): bandit encontró 1 problema(s) de severidad alta: 51 problemas (alta 1, media 1, baja 49); reglas: B101 ×46, B603 ×2, B401 ×1

## Estrategias de prueba (éxitos/intentos, ponderadas por fuerza)
- `import_smoke`: 33/59 (fuerza 0.7)
- `import_smoke+stub`: 0/36 (fuerza 0.7)
- `compileall`: 35/35 (fuerza 0.3)
- `pytest+stub`: 0/28 (fuerza 1.0)
- `pytest`: 1/28 (fuerza 1.0)
- `unittest+stub`: 0/24 (fuerza 1.0)
- `unittest`: 0/24 (fuerza 1.0)

## Temas más productivos
- python pytest (curiosidad): rendimiento 9.85 por búsqueda (1 búsquedas)
- python mypy (curiosidad): rendimiento 7.72 por búsqueda (1 búsquedas)
- python cli tool (semilla): rendimiento 7.27 por búsqueda (1 búsquedas)
- web scraping python (semilla): rendimiento 5.51 por búsqueda (1 búsquedas)
- task automation python (semilla): rendimiento 3.48 por búsqueda (1 búsquedas)
- python tox (curiosidad): rendimiento 0.84 por búsqueda (1 búsquedas)
- python tach (curiosidad): rendimiento 0.80 por búsqueda (1 búsquedas)
- python myorg (curiosidad): rendimiento 0.00 por búsqueda (1 búsquedas)

## Repos con mejor calidad medida
- nbQA-dev/nbQA: 99.6/100
- wemake-services/wemake-django-template: 96.6/100
- andreoliwa/nitpick: 87.0/100
- dry-python/returns: 86.0/100
- aapatre/Automatic-Udemy-Course-Enroller-GET-PAID-UDEMY-COURSES-for-FREE: 84.1/100
