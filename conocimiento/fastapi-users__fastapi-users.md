# fastapi-users/fastapi-users

- Estrellas: 6272 · Licencia: MIT · Puntuación: 81.14
- Calidad medida (docs, tipos, tests): 69.3/100
- Redacción del resumen: modelo (openai/gpt-oss-20b); (deducido) = el modelo lo supuso: no lo leyó en el README ni en el código

## Qué problema resuelve  
FastAPI Users ofrece un sistema completo de gestión de usuarios para aplicaciones FastAPI. Proporciona registro, inicio de sesión, restablecimiento de contraseña, verificación de e‑mail y autenticación social, todo listo para usar y altamente configurable. El objetivo es evitar la implementación manual de estos flujos, garantizando seguridad y compatibilidad con OpenAPI.

## Cómo se usa  
El paquete se integra creando una instancia de `FastAPIUsers` con los componentes necesarios (modelo de usuario, gestor de usuarios, backend de autenticación, etc.).  
```python
from fastapi import FastAPI
from fastapi_users import FastAPIUsers
from fastapi_users.db import SQLAlchemyUserDatabase
from fastapi_users.authentication import JWTAuthentication

app = FastAPI()
auth_backends = [JWTAuthentication(secret="SECRET", lifetime_seconds=3600)]
fastapi_users = FastAPIUsers(
    user_db=SQLAlchemyUserDatabase(User, database),
    auth_backends=auth_backends,
    user_manager=UserManager(),
)
app.include_router(fastapi_users.get_auth_router(auth_backends[0]), prefix="/auth/jwt", tags=["auth"])
```
El README no incluye otro ejemplo concreto.
(deducido: el ejemplo no aparece tal cual en el README)

## Cómo está organizado  
El código se distribuye en varios subpaquetes:  
- `authentication/` contiene los backends y transportes de autenticación.  
- `db/` ofrece adaptadores para bases de datos (SQLAlchemy, Beanie).  
- `router/` expone los endpoints de registro, login, etc.  
- `fastapi_users/` agrupa la lógica central, modelos base (`BaseUser`, `BaseOAuthAccount`) y la clase `FastAPIUsers` que enlaza todo.  
Los ejemplos y la documentación se encuentran en `examples/` y `docs/`.

## Qué se puede aprender  
- Arquitectura modular de un sistema de autenticación en FastAPI.  
- Uso de mixins (`UUIDIDMixin`, `IntegerIDMixin`) para validar identificadores.  
- Implementación de backends de autenticación con JWT, cookies y OAuth2.  
- Integración de modelos de usuario con diferentes ORMs (SQLAlchemy, Beanie).  
- Diseño de rutas y dependencias para inyectar el usuario actual en endpoints.  
- Estrategias de validación de contraseñas y manejo de tokens de verificación y restablecimiento.

## Patrones y técnicas
- asyncio / funciones async
- dataclasses
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- except: sin tipo (oculta errores): 1 vez/veces
- argumento mutable por defecto (def f(x=[])): 2 vez/veces

## Herramientas de análisis estático
- **ruff**: 107 avisos (más frecuentes: B008 ×68, I001 ×18, RET501 ×4)
- **bandit**: 583 problemas (alta 0, media 4, baja 579); reglas: B101 ×495, B105 ×68, B106 ×15
- **radon**: 2 bloques complejos (rango C o peor); la peor: test_get_login_response (tests/test_authentication_transport_cookie.py) con 20
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.77s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 20: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · AhmadHassan-BTed/CoDiver) …[unittest]]]  ## [[[[[Errores]]]]] comunes encontrados - [[[[[except]]]]]: [[[[[sin]]]]] [[[[[tipo]]]]] ([[[[[oculta]]]… - (nota · ScrapeGraphAI/scrapecraft) …requests]]], [[logging]] [[estructurado]]… - (nota · dosisod/refurb) …técnicas - [[asyncio]] / [[funciones]] [[async]] - [[[dataclasses]]] - [[pruebas]] con…
- (nota · mezbaul-h/june) …con [[[unittest]]]  ## [[[[[Errores]]]]] comunes encontrados - [[[[[except]]]]]: [[[[[sin]]]]] [[[[[tipo]]]]] ([[[[[oculta]]]… - (nota · ScrapeGraphAI/scrapecraft) …requests]]], [[[logging]]] [[[estructurado]]]… - (nota · dosisod/refurb) …técnicas - [[[asyncio]]] / [[[funciones]]] [[[async]]] - [[dataclasses]] - [[pruebas]… 
- (nota · xingag/spider_python) …estructurado  ## [[Errores]] comunes encontrados - [[except]]: [[sin]] [[tipo]] ([[oculta]]… - (nota · mezbaul-h/june) …CLI] con argparse - [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]] - [[cliente]] [[HTTP]] con [[requests]] - [dataclasses] - [[logging…
