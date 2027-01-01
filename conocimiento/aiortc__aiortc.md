# aiortc/aiortc

- Estrellas: 5136 · Licencia: BSD-3-Clause · Puntuación: 90.91
- Calidad medida (docs, tipos, tests): 73.5/100
- Redacción del resumen: modelo (openai/gpt-oss-20b); (deducido) = el modelo lo supuso: no lo leyó en el README ni en el código

## Qué problema resuelve  
`aiortc` ofrece una implementación de Web Real‑Time Communication (WebRTC) y Object Real‑Time Communication (ORTC) totalmente en Python. Permite intercambiar audio, vídeo y canales de datos entre pares, generando y analizando SDP, manejando ICE, DTLS, SRTP y SCTP, y soportando codecs como Opus, PCMU, PCMA, VP8 y H.264. Así, los desarrolladores pueden crear servidores de señalización, canales de datos, transmisiones de vídeo y aplicar procesamiento de medios (por ejemplo, visión por computador) sin depender de código nativo o de navegadores.

## Cómo se usa  
El README muestra un ejemplo mínimo de creación de una oferta y respuesta:

```python
from aiortc import RTCPeerConnection, RTCSessionDescription

pc = RTCPeerConnection()
offer = await pc.createOffer()
await pc.setLocalDescription(offer)

```

(El README no incluye más ejemplos de código; los ejemplos completos se encuentran en la carpeta *examples*.)
(deducido: el ejemplo no aparece tal cual en el README)

## Cómo está organizado  
El repositorio contiene:  
- **docs/**: documentación y archivos de configuración.  
- **examples/**: ocho scripts de ejemplo (datachannel‑cli, datachannel‑filexfer, datachannel‑vpn, janus, server, videostream‑cli, webcam).  
- **requirements/**: dependencias.  
- **src/aiortc/**: 33 módulos Python que implementan la API pública (p.ej. `RTCPeerConnection`, `RTCSessionDescription`, `VideoTransformTrack`).  
- **tests/**: 28 archivos de pruebas unitarias.  
- Archivos de configuración (`pyproject.toml`, `setup.py`, `.readthedocs.yaml`) y documentación de contribución.

## Qué se puede aprender  
- **Arquitectura WebRTC en Python**: cómo se modelan las sesiones, los tracks y los canales de datos.  
- **Manejo de protocolos**: generación y análisis de SDP, negociación ICE, DTLS, SRTP y SCTP.  
- **Programación asíncrona**: uso extensivo de `asyncio` y `async/await`.  
- **Estructura de proyectos Python**: organización de código, pruebas, documentación y empaquetado.  
- **Aplicaciones prácticas**: ejemplos de servidor de señalización, transferencia de archivos por data channel, VPN sobre WebRTC y procesamiento de vídeo en tiempo real.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con unittest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 117 problemas (alta 0, media 8, baja 109); reglas: B101 ×97, B104 ×8, B105 ×6
- **radon**: 47 bloques complejos (rango C o peor); la peor: parse (src/aiortc/sdp.py) con 74
- **vulture**: 2 elementos sin usar (variable ×2)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 74: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · absadiki/subsai) …[dataclasses]], [[[[logging]]]] [[[[estructurado]]]], [[[[pruebas]]]] con [pytest], [[[[pruebas]]]] con [[unittest]]… - (nota · nazdridoy/kokoro-tts) …[[[CLI]]] con [[[argparse]]], [[[asyncio]]] / [[[funciones]]] [[[async]]], [[dataclasses]], [[[logging]]] [[[estructurado]]], [[[pruebas]]] con… 
- (nota · gpustack/vox-box) …[pruebas]]]] con [[unittest]]… - (nota · nazdridoy/kokoro-tts) …[[[[CLI]]]] con [[[[argparse]]]], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], [[[dataclasses]]], [[[[logging]]]] [[[[estructurado]]]], [[[pruebas]… - (nota · vitalik/django-ninja) …[[argumento]]]] [[[[mutable]]]] por…
- (nota · 15r10nk/inline-snapshot) …ninja) …[[unittest]].  ## Patrones y técnicas - [asyncio] / [funciones] [async] - [[dataclasses]] - [[logging]] [[estructurado]] - [[pruebas]] con [pytest] - [[pruebas]] con [[unittest]]  ## Errores comunes encontrados - [[argumento]] [[mutable]] por [defecto…
