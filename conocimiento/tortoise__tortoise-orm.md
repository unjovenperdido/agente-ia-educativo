# tortoise/tortoise-orm

- Estrellas: 5649 · Licencia: Apache-2.0 · Puntuación: 91.26
- Calidad medida (docs, tipos, tests): 60.5/100
- Redacción del resumen: modelo (openai/gpt-oss-20b); (deducido) = el modelo lo supuso: no lo leyó en el README ni en el código

## Qué problema resuelve  
Tortoise ORM ofrece una capa de abstracción sobre bases de datos relacionales que permite a los desarrolladores trabajar con objetos Python en lugar de escribir SQL directamente. Su API, inspirada en Django, facilita la definición de modelos, relaciones y consultas de forma asíncrona con `asyncio`. Además, soporta múltiples motores (SQLite, PostgreSQL, MySQL, MS SQL, Oracle) y provee herramientas de migración y pruebas, lo que reduce la complejidad de la gestión de esquemas y la interacción con la base de datos.

## Cómo se usa  
```python
from tortoise.models import Model
from tortoise import fields, Tortoise, run_async

class User(Model):
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=50)

async def main():
    await Tortoise.init(db_url="sqlite://db.sqlite3", modules={"models": ["__main__"]})
    await Tortoise.generate_schemas()
    user = await User.create(name="Alice")
    print(user.id, user.name)

run_async(main())
```
*(El README incluye ejemplos similares en `examples/basic.py`.)*
(deducido: el ejemplo no aparece tal cual en el README)

## Cómo está organizado  
El repositorio se divide en varias carpetas principales:  
- `tortoise/` contiene el núcleo de la librería, con submódulos para backends, campos, migraciones y CLI.  
- `examples/` ofrece más de 130 scripts que ilustran distintos patrones de uso y frameworks (FastAPI, Sanic, etc.).  
- `tests/` alberga pruebas unitarias y de integración, organizadas por funcionalidad (backends, migraciones, campos).  
- `docs/` incluye documentación y ejemplos de uso.  
El punto de entrada es el comando `tortoise` que invoca `tortoise.cli:main`, y también se puede ejecutar como módulo con `tortoise/__main__.py`.

## Qué se puede aprender  
- **Diseño de ORMs**: cómo estructurar modelos, campos y relaciones de forma asíncrona.  
- **Migraciones**: uso de la API de migraciones para versionar esquemas.  
- **Pruebas asíncronas**: patrones de fixtures y configuración de bases de datos en tests con `pytest`.  
- **Integración con frameworks**: ejemplos de uso con FastAPI, Sanic, Quart, etc., mostrando cómo integrar la capa ORM en aplicaciones web.  
- **Buenas prácticas de código**: uso de `asyncio`, tipado, documentación y pruebas, todo en un proyecto de código abierto.

## Patrones y técnicas
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 282 avisos (más frecuentes: RUF012 ×159, RUF059 ×73, PYI036 ×15)
- **bandit**: 4098 problemas (alta 0, media 45, baja 4053); reglas: B101 ×4015, B608 ×42, B105 ×28
- **radon**: 104 bloques complejos (rango C o peor); la peor: format_annotation (docs/sphinx_autodoc_typehints.py) con 65
- **vulture**: 189 elementos sin usar (variable ×188, import ×1)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.42s)
- `import_smoke+stub` → **fail** (0.42s)
- `compileall` → **ok** (0.57s)
- `pytest` → **fail** (0.72s)
- `unittest` → **fail** (0.72s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 65: difícil de probar y mantener.
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **dependencias**: Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements).
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.

## Recuerdos relacionados (de repos anteriores)
- (nota · graphql-python/graphene-sqlalchemy) …[asyncio]] / [[funciones]] [[async]], [dataclasses], [[logging]] [[estructurado]], [[pruebas]] con [[pytest]], [[pruebas]] con [[unittest]].  ## Patrones y técnicas - [[asyncio]] / [[funciones]] [[async]] - [dataclasses] - [[logging]] [[estructurado]] - [[pruebas]] con [[pytest]…
- (nota · getludic/ludic) …nota · [pytest]-dev/[pytest]) …[CLI] con [argparse], [[asyncio]] / [[funciones]] [[async]], [cliente] [HTTP] con [requests], [[dataclasses]], [logging] [estructurado], [[pruebas]] con [[pytest]], [[pruebas]] con [unittest].  ## Patrones…
- (nota · plbrault/youre-the-os) …uso]]]]] de [[[[[eval]]]]]/[[[[[exec]]]]] ([[[[[riesgo]]]]… - (nota · [[[[pytest]]]]-dev/[[[[pytest]]]]) …[[[argparse]]] - [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]] - cliente HTTP con requests - [[[[[dataclasses]]]]] - [[[logging]]] [[[estructurado]]] - [[[[[pruebas]]]]] con [[[[[pytest]]]]] - [[[[[pruebas]]… 
