# Kludex/uvicorn

- Estrellas: 11246 · Licencia: BSD-3-Clause · Puntuación: 85.86
- Calidad medida (docs, tipos, tests): 69.6/100
- Redacción del resumen: modelo (openai/gpt-oss-20b); (deducido) = el modelo lo supuso: no lo leyó en el README ni en el código

## Qué problema resuelve  
Uvicorn es un servidor web ASGI para Python que permite ejecutar aplicaciones asíncronas. Proporciona soporte para HTTP/1.1, HTTP/2 y WebSockets, y facilita la ejecución de frameworks que requieren conexiones de larga duración o tareas en segundo plano, algo que WSGI no maneja bien.

## Cómo se usa  
```bash
pip install uvicorn[standard]
uvicorn example:app
```
En el archivo `example.py` se define una aplicación ASGI simple:

```python
async def app(scope, receive, send):
    assert scope['type'] == 'http'
    await send({'type': 'http.response.start', 'status': 200,
                'headers': [(b'content-type', b'text/plain')]})
    await send({'type': 'http.response.body', 'body': b'Hello, world!'})
```

El comando `uvicorn example:app` lanza el servidor y sirve la aplicación.
(deducido: el ejemplo no aparece tal cual en el README)

## Cómo está organizado  
El código se distribuye en varios paquetes:

- `uvicorn/` contiene la lógica principal: `main.py` (punto de entrada), `config.py`, `loops/`, `middleware/`, `protocols/`, `lifespan/`, `supervisors/`.  
- `uvicorn/_subprocess.py` gestiona la creación y supervisión de procesos hijos.  
- `uvicorn/_types.py` define tipos y eventos ASGI (HTTP, WebSocket, Lifespan).  
- `scripts/` y `tests/` albergan utilidades y pruebas.  
- `docs/` contiene la documentación y ejemplos.

El servidor se ejecuta a través de la función `uvicorn.main:main`, y también se puede invocar como módulo con `uvicorn/__main__.py`.

## Qué se puede aprender  
- **Arquitectura ASGI**: cómo se estructuran los eventos y scopes en una aplicación asíncrona.  
- **Gestión de procesos**: uso de `multiprocessing` y supervisión de procesos hijos con `uvicorn._subprocess`.  
- **Configuración flexible**: la clase `Config` permite ajustar el servidor (puerto, host, SSL, reload, etc.).  
- **Extensibilidad**: los módulos `middleware/` y `protocols/` muestran cómo se pueden añadir capas de procesamiento y protocolos personalizados.  
- **Pruebas y calidad**: el proyecto incluye pruebas con `pytest` y `unittest`, demostrando buenas prácticas de testing en proyectos asíncronos.

## Patrones y técnicas
- CLI con click
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 966 problemas (alta 1, media 5, baja 960); reglas: B101 ×946, B311 ×8, B108 ×4
- **radon**: 28 bloques complejos (rango C o peor); la peor: send (uvicorn/protocols/http/zttp_impl.py) con 40
- **vulture**: 1 elementos sin usar (variable ×1)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.22s)
- `compileall` → **ok** (0.32s)
- `pytest` → **fail** (0.92s)
- `unittest` → **fail** (0.72s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 966 problemas (alta 1, media 5, baja 960); reglas: B101 ×946, B311 ×8, B108 ×4
- **complejidad**: Función con complejidad ciclomática 40: difícil de probar y mantener.
- **dependencias**: Falta el módulo 'uvicorn._version'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **dependencias**: Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements).
- **dependencias**: Falta el módulo 'uvicorn._version'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.

## Recuerdos relacionados (de repos anteriores)
- (nota · seapagan/fastapi-template) …[CLI] con [click], [asyncio] / [funciones] [async], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [click] - [asyncio] / [funciones] [async]…
- (nota · dymmond/edgy) …[click]] - [[asyncio]] / [[funciones]] [[async]]… - (nota · pallets/[click]) …[[click]]) …[[[CLI]]] con [[[click]]], [[asyncio]] / [[funciones]] [[async]], [[[dataclasses]]], [[logging]] [[estructurado]], [[[pruebas]]] con [[[pytest]]], [[[pruebas]]] con [[[unittest]]].  ## Patrones…
- (nota · level09/enferno) …[click]]] - [[[asyncio]]] / [[[funciones]]] [[[async]]]… - (nota · pallets/[[click]]) …[[[click]]]) …[[[[CLI]]]] con [[[[click]]]], [[[asyncio]]] / [[[funciones]]] [[[async]]], [[[dataclasses]]], [[[[logging]]]] [[[[estructurado]]]], [[[[pruebas]]]] con [[[[pytest]]]], [[[[pruebas]]]] con [[[unittest]]].  ## Patrones… 
