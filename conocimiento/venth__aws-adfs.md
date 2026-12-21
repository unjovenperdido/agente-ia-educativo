# venth/aws-adfs

- Estrellas: 292 · Licencia: MIT · Puntuación: 66.57
- Calidad medida (docs, tipos, tests): 41.4/100

## Qué hace y cómo está hecho
Este repositorio tiene 34 archivos Python y 230 funciones. Patrones detectados: CLI con click, cliente HTTP con requests, logging estructurado, pruebas con pytest, pruebas con unittest.

## Patrones y técnicas
- CLI con click
- cliente HTTP con requests
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- except: sin tipo (oculta errores): 5 vez/veces

## Herramientas de análisis estático
- **ruff**: 342 avisos (más frecuentes: UP032 ×122, LOG015 ×60, UP025 ×53)
- **bandit**: 97 problemas (alta 2, media 1, baja 94); reglas: B101 ×80, B105 ×12, B404 ×2
- **radon**: 10 bloques complejos (rango C o peor); la peor: login (aws_adfs/login.py) con 20
- **vulture**: 43 elementos sin usar (variable ×42, import ×1)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.05s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 2 problema(s) de severidad alta: 97 problemas (alta 2, media 1, baja 94); reglas: B101 ×80, B105 ×12, B404 ×2
- **complejidad**: Función con complejidad ciclomática 20: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · jmathai/elodie) …[unittest].  ## Patrones y técnicas - [CLI] con [click] - [cliente] [HTTP] con [requests] - [logging] [estructurado] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [except]: [sin]…
- (nota · TheBlewish/Automated-AI-Web-Researcher-Ollama) …[requests]]], [dataclasses], [[logging]] [[estructurado]], [[pruebas]] con [[pytest]], [[pruebas]] con [unittest].  ## Patrones y… - (nota · pndurette/gTTS) …[CLI] con [click], [[[cliente]]] [[[HTTP]]] con [[[requests]]], [[logging]] [[estructurado]…
- (nota · context-machine-lab/sleepless-agent) …[CLI]] con [argparse] - [asyncio] / [funciones] [async] - [[cliente]] [[HTTP]] con [[requests]] - [dataclasses] - [[logging]] [[estructurado]] - [pruebas] con [pytest] - [pruebas] con [unittest]  ## Errores comunes encontrados - [[except]]: [sin]…
