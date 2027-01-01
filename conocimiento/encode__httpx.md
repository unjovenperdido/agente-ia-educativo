# encode/httpx

- Estrellas: 16276 · Licencia: BSD-3-Clause · Puntuación: 84.52
- Calidad medida (docs, tipos, tests): 61.9/100
- Redacción del resumen: modelo (openai/gpt-oss-20b); (deducido) = el modelo lo supuso: no lo leyó en el README ni en el código

## Qué problema resuelve  
HTTPX ofrece un cliente HTTP completo para Python que combina la familiaridad de `requests` con funcionalidades modernas: soporte nativo de HTTP/1.1 y HTTP/2, API síncrona y asíncrona, y un cliente de línea de comandos integrado. Permite a los desarrolladores enviar peticiones HTTP, manejar sesiones con cookies, autenticación básica/digest, proxies, y trabajar directamente con aplicaciones WSGI/ASGI, todo con un único paquete.

## Cómo se usa  
```pycon
>>> import httpx
>>> r = httpx.get('[enlace omitido]
>>> r.status_code
200
>>> r.text[:100]
'<!doctype html>\n\n\nExample Domain...'
```
Para usar el cliente asíncrono:
```pycon
>>> async with httpx.AsyncClient() as client:
...     r = await client.post('[enlace omitido] json={'key': 'value'})
...     print(r.json())
```
El cliente de línea de comandos se instala con `pip install 'httpx[cli]'` y se invoca como `httpx [enlace omitido]
(deducido: el ejemplo no aparece tal cual en el README)

## Cómo está organizado  
El código fuente se encuentra en la carpeta `httpx/`, con 23 archivos `.py` que definen la API pública: funciones de solicitud (`request`, `get`, `post`, etc.), clases de cliente (`Client`, `AsyncClient`, `BaseClient`), autenticación (`Auth`, `BasicAuth`, `DigestAuth`), y utilidades de codificación (`encode_json`, `encode_multipart_data`).  
La subcarpeta `_transports/` contiene implementaciones de transporte, incluyendo soporte para WSGI/ASGI.  
Los tests están en `tests/`, organizados por funcionalidad (`client/`, `fixtures/`, `models/`).  
El proyecto incluye documentación en `docs/` y un cliente CLI basado en `click` (punto de entrada `httpx:main`).  

## Qué se puede aprender  
- **Diseño de API**: cómo crear una interfaz coherente y compatible con `requests` mientras se añaden nuevas características.  
- **Soporte asíncrono**: uso de `asyncio` y `AsyncClient` para peticiones concurrentes.  
- **Manejo de autenticación**: implementación de clases de autenticación extensibles (`Auth`, `BasicAuth`, `DigestAuth`).  
- **Gestión de sesiones y cookies**: persistencia de cookies y conexión pooling.  
- **Pruebas y cobertura**: estructura de tests con `pytest` y cobertura del 100 %.  
- **CLI con `click`**: integración de un cliente de línea de comandos dentro de la misma librería.

## Patrones y técnicas
- CLI con click
- asyncio / funciones async
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 1333 problemas (alta 1, media 8, baja 1324); reglas: B101 ×1295, B106 ×23, B301 ×8
- **radon**: 23 bloques complejos (rango C o peor); la peor: urlparse (httpx/_urlparse.py) con 48
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.32s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 1333 problemas (alta 1, media 8, baja 1324); reglas: B101 ×1295, B106 ×23, B301 ×8
- **complejidad**: Función con complejidad ciclomática 48: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · seapagan/fastapi-template) …[CLI] con [click], [asyncio] / [funciones] [async], dataclasses, [logging] [estructurado], [pruebas] con [pytest], [pruebas] con unittest.  ## Patrones y técnicas - [CLI] con [click] - [asyncio] / [funciones] [async]…
- (nota · dymmond/edgy) …[CLI]] con [[click]] - [[asyncio]] / [[funciones]] [[async]]… - (nota · pallets/[click]) …[[click]]) …[[[CLI]]] con [[[click]]], [[asyncio]] / [[funciones]] [[async]], [[dataclasses]], [[logging]] [[estructurado]], [[[pruebas]]] con [[[pytest]]], [[[pruebas]]] con…
- (nota · stabldev/torrra) …[CLI]] con [[click]] - [[asyncio]] / [[funciones]] [[async]] - [dataclasses] - [[pruebas]]… - (nota · seapagan/fastapi-template) …[[CLI]] con [[click]], [[asyncio]] / [[funciones]] [[async]], [dataclasses], [logging] [estructurado], [[pruebas]] con [[pytest]…
