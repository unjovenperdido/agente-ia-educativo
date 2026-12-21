# currycan/HaTickets

- Estrellas: 652 · Licencia: Apache-2.0 · Puntuación: 66.62
- Calidad medida (docs, tipos, tests): 51.8/100

## Qué hace y cómo está hecho
Este repositorio tiene 77 archivos Python y 2446 funciones. Patrones detectados: CLI con argparse, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 806 avisos (más frecuentes: SIM117 ×207, UP045 ×145, BLE001 ×132)
- **bandit**: 2864 problemas (alta 1, media 67, baja 2796); reglas: B101 ×2693, B314 ×49, B405 ×31
- **radon**: 131 bloques complejos (rango C o peor); la peor: run_ticket_grabbing (mobile/damai_app/orchestrator.py) con 204
- **vulture**: 25 elementos sin usar (variable ×25)

## Experimentos (prueba y error)
- `pytest` → **timeout** (20.01s)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 2864 problemas (alta 1, media 67, baja 2796); reglas: B101 ×2693, B314 ×49, B405 ×31
- **complejidad**: Función con complejidad ciclomática 204: difícil de probar y mantener.
- **timeout**: Superó 20.01s: probablemente un bucle infinito, espera de entrada del usuario o proceso demasiado lento.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · MemPalace/mempalace) …[CLI] con [argparse], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest]…
- (nota · gorakhargosh/watchdog) …[CLI] con [argparse], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - [logging] [estructurado] - [pruebas] con [pytest]…
- (nota · ionelmc/pytest-benchmark) …[pytest]-bdd) …[[CLI]] con [[argparse]], [dataclasses], [[logging]] [[estructurado]], [[pruebas]] con [[pytest]], [[pruebas]] con [[unittest]].  ## Patrones y técnicas - [[CLI]] con [[argparse]] - [dataclasses] - [[logging]] [[estructurado]] - [[pruebas]…
