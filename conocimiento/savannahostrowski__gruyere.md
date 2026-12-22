# savannahostrowski/gruyere

- Estrellas: 299 · Licencia: MIT · Puntuación: 63.08
- Calidad medida (docs, tipos, tests): 65.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 4 archivos Python y 46 funciones. Patrones detectados: dataclasses, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- dataclasses
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 59 problemas (alta 0, media 0, baja 59); reglas: B101 ×59
- **radon**: 3 bloques complejos (rango C o peor); la peor: main (gruyere/main.py) con 30
- **vulture**: 1 elementos sin usar (variable ×1)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 30: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · jasperan/whatsapp-osint) …CLI con argparse, [dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - CLI con argparse - [dataclasses] - logging estructurado - [pruebas] con [pytest]…
- (nota · fastapi/typer) …[dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [dataclasses] - logging estructurado - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados…
- (nota · MemPalace/mempalace) …CLI con argparse, [dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - CLI con argparse - [dataclasses] - logging estructurado - [pruebas] con [pytest]…
