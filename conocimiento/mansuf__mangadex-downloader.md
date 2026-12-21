# mansuf/mangadex-downloader

- Estrellas: 951 · Licencia: MIT · Puntuación: 59.2
- Calidad medida (docs, tipos, tests): 28.2/100

## Qué hace y cómo está hecho
Este repositorio tiene 70 archivos Python y 743 funciones. Patrones detectados: CLI con argparse, cliente HTTP con requests, dataclasses, logging estructurado.

## Patrones y técnicas
- CLI con argparse
- cliente HTTP con requests
- dataclasses
- logging estructurado

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 320 avisos (más frecuentes: UP031 ×53, I001 ×51, PIE790 ×38)
- **bandit**: 35 problemas (alta 1, media 22, baja 12); reglas: B608 ×22, B105 ×6, B404 ×2
- **radon**: 32 bloques complejos (rango C o peor); la peor: RawVolume (mangadex_downloader/format/raw.py) con 31
- **vulture**: 3 elementos sin usar (variable ×3)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.61s)
- `compileall` → **ok** (0.14s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 35 problemas (alta 1, media 22, baja 12); reglas: B608 ×22, B105 ×6, B404 ×2
- **complejidad**: Función con complejidad ciclomática 31: difícil de probar y mantener.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).

## Recuerdos relacionados (de repos anteriores)
- (nota · Bee-Mar/mmpm) …[CLI]] con [[argparse]], [[[cliente]]] [[[HTTP]]] con [[[requests]]], [[dataclasses]], [[[logging]]] [[[estructurado]]], [[pruebas]] con [pytest], [[pruebas]] con [[unittest]].  ## Patrones y técnicas - [[CLI]] con [[argparse]] - [[[cliente]]] [[[HTTP]…
- (nota · aaravshah1311/Agent-2) …[CLI] con [argparse], asyncio / funciones async, [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], pruebas con pytest, pruebas con unittest.  ## Patrones y técnicas - [CLI] con…
- (nota · Matteo842/SaveState) …[CLI] con [argparse], [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado].  ## Patrones y técnicas - [CLI] con [argparse] - [cliente] [HTTP] con [requests] - [dataclasses] - [logging] [estructurado]  ## Errores…
