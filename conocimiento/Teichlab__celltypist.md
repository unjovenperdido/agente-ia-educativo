# Teichlab/celltypist

- Estrellas: 517 · Licencia: MIT · Puntuación: 65.84
- Calidad medida (docs, tipos, tests): 69.0/100

## Qué hace y cómo está hecho
Este repositorio tiene 11 archivos Python y 52 funciones. Patrones detectados: CLI con click, cliente HTTP con requests, logging estructurado.

## Patrones y técnicas
- CLI con click
- cliente HTTP con requests
- logging estructurado

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 157 avisos (más frecuentes: F541 ×45, UP045 ×38, UP007 ×22)
- **bandit**: 2 problemas (alta 0, media 1, baja 1); reglas: B403 ×1, B301 ×1
- **radon**: 13 bloques complejos (rango C o peor); la peor: train (celltypist/train.py) con 28
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **ok** (2.88s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 28: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · apastel/ytmusic-deleter) …[CLI] con [click], [cliente] [HTTP] con [requests], [logging] [estructurado], pruebas con pytest.  ## Patrones y técnicas - [CLI] con [click] - [cliente] [HTTP] con [requests] - [logging] [estructurado]…
- (nota · peternaame-boop/ytm-player) …[CLI] con [click], asyncio / funciones async, [cliente] [HTTP] con [requests], dataclasses, [logging] [estructurado], pruebas con pytest, pruebas con unittest.  ## Patrones y técnicas - [CLI] con…
- (nota · jmathai/elodie) …[CLI] con [click], [cliente] [HTTP] con [requests], [logging] [estructurado], pruebas con pytest, pruebas con unittest.  ## Patrones y técnicas - [CLI] con [click] - [cliente] [HTTP] con…
