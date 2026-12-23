# drajb/whisper-local

- Estrellas: 226 · Licencia: MIT · Puntuación: 73.7
- Calidad medida (docs, tipos, tests): 49.7/100

## Qué hace y cómo está hecho
Este repositorio tiene 122 archivos Python y 2005 funciones. Patrones detectados: CLI con argparse, dataclasses, logging estructurado, pruebas con unittest.

## Patrones y técnicas
- CLI con argparse
- dataclasses
- logging estructurado
- pruebas con unittest

## Errores comunes encontrados
- except: sin tipo (oculta errores): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 1074 avisos (más frecuentes: BLE001 ×321, I001 ×201, PLR0402 ×128)
- **bandit**: 125 problemas (alta 1, media 6, baja 118); reglas: B110 ×62, B603 ×25, B404 ×19
- **radon**: 63 bloques complejos (rango C o peor); la peor: main (src/whisper_key/main.py) con 67
- **vulture**: 7 elementos sin usar (variable ×7)

## Experimentos (prueba y error)
- `pytest` → **ok** (14.84s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 125 problemas (alta 1, media 6, baja 118); reglas: B110 ×62, B603 ×25, B404 ×19
- **complejidad**: Función con complejidad ciclomática 67: difícil de probar y mantener.
- **exito**: La estrategia 'pytest' pasó (fuerza 1.0).

## Recuerdos relacionados (de repos anteriores)
- (nota · 8go/matrix-commander) …[CLI]] con [[argparse]] - [asyncio] / [funciones] [async] - [dataclasses] - [[logging]] [[estructurado]] - [[pruebas]] con [pytest] - [[pruebas]] con [unittest]  ## [Errores] comunes encontrados - [[except]]: [[sin]] [[tipo]] ([oculta] [errores]… - (nota…
- (nota · mezbaul-h/june) …[estructurado]]].  ## Patrones y técnicas - [[CLI]] con [argparse] - [[asyncio]] / [[funciones]] [[async]] - [cliente] [HTTP] con [requests] - [dataclasses] - [[[logging]]] [[[estructurado]]]  ## [[Errores]] comunes encontrados - [[[except]]]: [[[sin]]] [[[tipo]]] ([[[oculta]…
- (nota · pyeventsourcing/eventsourcing) …[unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [dataclasses] - [logging] [estructurado] - [pruebas] con pytest - [pruebas] con [unittest]  ## [Errores] comunes encontrados - [except]: [sin] [tipo] ([oculta] [errores]…
