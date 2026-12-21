# reubano/csv2ofx

- Estrellas: 224 · Licencia: MIT · Puntuación: 76.45
- Calidad medida (docs, tipos, tests): 57.3/100

## Qué hace y cómo está hecho
Este repositorio tiene 43 archivos Python y 99 funciones. Patrones detectados: CLI con argparse, pruebas con pytest.

## Patrones y técnicas
- CLI con argparse
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 27 problemas (alta 1, media 0, baja 26); reglas: B101 ×21, B607 ×2, B603 ×2
- **radon**: 7 bloques complejos (rango C o peor); la peor: run (csv2ofx/main.py) con 28
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.07s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 27 problemas (alta 1, media 0, baja 26); reglas: B101 ×21, B607 ×2, B603 ×2
- **complejidad**: Función con complejidad ciclomática 28: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · MemPalace/mempalace) …[CLI] con [argparse], dataclasses, logging estructurado, [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [argparse] - dataclasses - logging estructurado - [pruebas] con [pytest]…
- (nota · gorakhargosh/watchdog) …[CLI] con [argparse], dataclasses, logging estructurado, [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [argparse] - dataclasses - logging estructurado - [pruebas] con [pytest]…
- (nota · currycan/HaTickets) …[CLI] con [argparse], dataclasses, logging estructurado, [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [argparse] - dataclasses - logging estructurado - [pruebas] con [pytest]…
