# wyfo/apischema

- Estrellas: 243 · Licencia: MIT · Puntuación: 73.65
- Calidad medida (docs, tipos, tests): 59.9/100

## Qué hace y cómo está hecho
Este repositorio tiene 200 archivos Python y 543 funciones. Patrones detectados: asyncio / funciones async, dataclasses, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 1402 avisos (más frecuentes: UP045 ×523, UP006 ×332, UP035 ×224)
- **bandit**: 438 problemas (alta 0, media 4, baja 434); reglas: B101 ×430, B105 ×3, B307 ×2
- **radon**: 36 bloques complejos (rango C o peor); la peor: deserialize (apischema/deserialization/methods.py) con 61
- **vulture**: 38 elementos sin usar (variable ×38)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.27s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 61: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · artbyjazi/autoclip) …encontrados - [[uso]] de [[eval]]/[[exec]] ([riesgo]… - (nota · fastapi/sqlmodel) …y técnicas - [[asyncio]] / [[funciones]] [[async]] - [[dataclasses]] - [[logging]] [[estructurado]] - [[pruebas]] con [[pytest]] - [[pruebas]] con [unittest]  ## Errores…
- (nota · Andarius/piou) …y técnicas - [[[asyncio]]] / [[[funciones]]] [[[async]]] - [[[dataclasses]]] - [[logging]] [[estructurado]] - [[[pruebas]]] con [[[pytest]]] - [[[pruebas]]] con [[unittest]]  ## Errores comunes encontrados - [[[uso]]] de [[[eval]]]/[[[exec]]] ([[riesgo]] de [seguridad…
- (nota · P1kaj1uu/ChattyPlay-Agent) …tui) …[[[uso]]]]]] de [[[[[[eval]]]]]]/[[[[[[exec]]]]]] ([[[[[riesgo]]]]… - (nota · [[[pytest]]]-dev/[[[pytest]]]) …[[argparse]] - [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]] - [cliente] [HTTP] con [requests] - [[[[dataclasses]]]] - [[[logging]]] [[[estructurado]]] - [[[[pruebas]… - (nota · akfamily…
