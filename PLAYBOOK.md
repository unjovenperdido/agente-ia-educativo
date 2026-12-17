# Manual aprendido por el agente

Resumen automático: el agente prioriza estrategias con pruebas reales, repite las que mejor funcionan y explora temas nuevos según su rendimiento.

Generado: 2026-12-17 15:52 UTC · Ciclo 19 · Repos estudiados: 20

## Reglas que se repiten (errores y correcciones)
- **correccion** (47 veces): Se creó un stub para 'autoscraper' y se reintentó: resultado fail.
- **dependencias** (18 veces): Falta el módulo 'bs4'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **desconocido** (11 veces): Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **pruebas** (2 veces): Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).

## Estrategias de prueba (éxitos/intentos, ponderadas por fuerza)
- `import_smoke+stub`: 0/21 (fuerza 0.7)
- `import_smoke`: 8/20 (fuerza 0.7)
- `compileall`: 17/17 (fuerza 0.3)
- `unittest+stub`: 0/13 (fuerza 1.0)
- `pytest+stub`: 0/13 (fuerza 1.0)
- `pytest`: 1/11 (fuerza 1.0)
- `unittest`: 0/10 (fuerza 1.0)

## Temas más productivos
- python cli tool (semilla): rendimiento 5.82 por búsqueda (1 búsquedas)
- web scraping python (semilla): rendimiento 4.36 por búsqueda (1 búsquedas)

## Repos con mejor calidad medida
- tirth8205/code-review-graph: 73.1/100
- tox-dev/tox: 72.6/100
- kellyjonbrazil/jc: 68.1/100
- D4Vinci/Scrapling: 65.8/100
- dosisod/refurb: 65.1/100
