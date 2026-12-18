# Manual aprendido por el agente

Resumen automático: el agente prioriza estrategias con pruebas reales, repite las que mejor funcionan y explora temas nuevos según su rendimiento.

Generado: 2026-12-18 04:47 UTC · Ciclo 39 · Repos estudiados: 39

## Reglas que se repiten (errores y correcciones)
- **correccion** (69 veces): Se creó un stub para 'autoscraper' y se reintentó: resultado fail.
- **desconocido** (26 veces): Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **dependencias** (25 veces): Falta el módulo 'bs4'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **pruebas** (5 veces): Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).

## Estrategias de prueba (éxitos/intentos, ponderadas por fuerza)
- `import_smoke`: 19/39 (fuerza 0.7)
- `import_smoke+stub`: 0/29 (fuerza 0.7)
- `compileall`: 29/29 (fuerza 0.3)
- `unittest+stub`: 0/20 (fuerza 1.0)
- `pytest+stub`: 0/20 (fuerza 1.0)
- `pytest`: 1/20 (fuerza 1.0)
- `unittest`: 0/18 (fuerza 1.0)

## Temas más productivos
- python cli tool (semilla): rendimiento 7.27 por búsqueda (1 búsquedas)
- python pytest (curiosidad): rendimiento 5.85 por búsqueda (1 búsquedas)
- web scraping python (semilla): rendimiento 5.51 por búsqueda (1 búsquedas)
- task automation python (semilla): rendimiento 2.67 por búsqueda (1 búsquedas)

## Repos con mejor calidad medida
- aapatre/Automatic-Udemy-Course-Enroller-GET-PAID-UDEMY-COURSES-for-FREE: 84.1/100
- KnifeLemon/Droidline: 79.1/100
- pytest-dev/pytest-bdd: 76.3/100
- pytest-dev/pytest: 73.6/100
- tirth8205/code-review-graph: 73.1/100
