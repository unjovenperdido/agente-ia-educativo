# ente0/hashCrack

- Estrellas: 229 · Licencia: GPL-3.0 · Puntuación: 65.66
- Calidad medida (docs, tipos, tests): 59.0/100

## Qué hace y cómo está hecho
Este repositorio tiene 17 archivos Python y 125 funciones. Patrones detectados: CLI con argparse, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 34 avisos (más frecuentes: I001 ×9, C408 ×9, BLE001 ×5)
- **bandit**: 12 problemas (alta 2, media 0, baja 10); reglas: B603 ×5, B404 ×3, B605 ×2
- **radon**: 4 bloques complejos (rango C o peor); la peor: build_command (src/tui.py) con 26
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 2 problema(s) de severidad alta: 12 problemas (alta 2, media 0, baja 10); reglas: B603 ×5, B404 ×3, B605 ×2
- **complejidad**: Función con complejidad ciclomática 26: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · reubano/csv2ofx) …mempalace) …[[CLI]] con [[argparse]], dataclasses, logging estructurado, [[pruebas]] con [pytest], [[pruebas]] con [unittest].  ## Patrones y técnicas - [[CLI]] con [[argparse]] - dataclasses - logging estructurado - [[pruebas]] con…
- (nota · swansonk14/typed-argument-parser) …[CLI] con [argparse], dataclasses, [pruebas] con pytest, [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - dataclasses - [pruebas] con pytest - [pruebas] con [unittest]  ## Errores…
- (nota · graphite-project/whisper) …[CLI] con [argparse], logging estructurado, [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - logging estructurado - [pruebas] con [unittest]  ## Errores comunes encontrados - Ninguno detectado…
