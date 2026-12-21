# py-pdf/pdfly

- Estrellas: 583 · Licencia: BSD-3-Clause · Puntuación: 79.29
- Calidad medida (docs, tipos, tests): 76.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 46 archivos Python y 238 funciones. Patrones detectados: CLI con argparse, dataclasses, pruebas con pytest.

## Patrones y técnicas
- CLI con argparse
- dataclasses
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 373 problemas (alta 0, media 1, baja 372); reglas: B101 ×361, B603 ×5, B404 ×3
- **radon**: 10 bloques complejos (rango C o peor); la peor: update_lines (pdfly/update_offsets.py) con 44
- **vulture**: 1 elementos sin usar (variable ×1)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.11s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 44: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · tkarabela/pysubs2) …[CLI] con [argparse], [dataclasses], logging estructurado, [pruebas] con [pytest].  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - logging estructurado - [pruebas] con [pytest]  ## Errores comunes encontrados…
- (nota · jasperan/whatsapp-osint) …[CLI] con [argparse], [dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - logging estructurado - [pruebas] con [pytest]…
- (nota · MemPalace/mempalace) …[CLI] con [argparse], [dataclasses], logging estructurado, [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - logging estructurado - [pruebas] con [pytest]…
