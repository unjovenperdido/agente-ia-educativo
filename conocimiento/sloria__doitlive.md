# sloria/doitlive

- Estrellas: 3576 · Licencia: MIT · Puntuación: 74.05
- Calidad medida (docs, tipos, tests): 43.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 18 archivos Python y 169 funciones. Patrones detectados: CLI con click, pruebas con pytest.

## Patrones y técnicas
- CLI con click
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 146 problemas (alta 0, media 8, baja 138); reglas: B101 ×121, B604 ×8, B603 ×8
- **radon**: 3 bloques complejos (rango C o peor); la peor: run (src/doitlive/cli.py) con 17
- **vulture**: 3 elementos sin usar (variable ×3)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · pallets/click) …[CLI] con [click], dataclasses, logging estructurado, [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [click] - dataclasses - logging estructurado - [pruebas] con [pytest]…
- (nota · jmuncor/tokentap) …[CLI] con [click], asyncio / funciones async, [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [click] - asyncio / funciones async - [pruebas] con [pytest]…
- (nota · ewels/rich-click) …[CLI] con [click], asyncio / funciones async, dataclasses, logging estructurado, [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [click] - asyncio / funciones async…
