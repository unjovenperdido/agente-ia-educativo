# nonebot/nonebot2

- Estrellas: 7791 · Licencia: MIT · Puntuación: 84.74
- Calidad medida (docs, tipos, tests): 73.1/100
- Redacción del resumen: modelo (openai/gpt-oss-20b); (deducido) = el modelo lo supuso: no lo leyó en el README ni en el código

## Qué problema resuelve  
NoneBot es un framework de bots asíncronos multiplataforma escrito en Python. Su objetivo es simplificar la creación, configuración y despliegue de bots que interactúen con distintas plataformas (OneBot v11/v12, etc.) mediante una API coherente y extensible. Proporciona mecanismos de inyección de dependencias, manejo de eventos, configuración centralizada y soporte para pruebas unitarias.

## Cómo se usa  
El README no incluye un fragmento de código de ejemplo.  
*(No consta en el README ni en el código analizado.)*

## Cómo está organizado  
El repositorio se estructura en varias carpetas principales:

- **nonebot/** – Contiene el núcleo del framework: adaptadores, drivers, plugins, dependencias y módulos internos.  
- **packages/** – Paquetes adicionales, como `nonebot-plugin-docs`.  
- **scripts/** – Utilidades de línea de comandos y scripts de ayuda.  
- **tests/** – Test suite con 67 archivos, organizados en subcarpetas por funcionalidad (bad_plugins, dynamic, plugins, etc.).  
- **website/** – Documentación generada y archivos estáticos.  
- **assets/** – Recursos estáticos.  
- **.editorconfig, .gitattributes, .gitignore, etc.** – Configuraciones de estilo y herramientas de CI.

El módulo `nonebot/__init__.py` expone la API pública: funciones para obtener el driver, adaptadores, bots, inicializar y ejecutar el bot. Otros módulos (`compat.py`, `config.py`, `consts.py`, `exception.py`) definen utilidades de tipado, configuración, constantes y excepciones.

## Qué se puede aprender  
- **Arquitectura de un framework asíncrono**: separación de drivers, adaptadores y plugins.  
- **Inyección de dependencias**: uso de `FieldInfo` y `ModelField` para validar y suministrar dependencias.  
- **Gestión de configuración**: clases `Env`, `Config` y fuentes de configuración (`BaseSettingsSource`, `DotEnvSettingsSource`).  
- **Manejo de excepciones**: jerarquía de excepciones específicas (`ParserExit`, `ProcessException`, `IgnoredException`).  
- **Pruebas con pytest**: la carpeta `tests` muestra cómo estructurar pruebas para cada componente.  
- **Buenas prácticas de estilo**: uso de Black, Ruff, Pyright y pre‑commit para mantener código limpio y tipado.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 793 problemas (alta 0, media 2, baja 791); reglas: B101 ×789, B110 ×1, B104 ×1
- **radon**: 38 bloques complejos (rango C o peor); la peor: test_http_client_session (tests/test_driver.py) con 70
- **vulture**: 14 elementos sin usar (variable ×12, import ×2)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.57s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 70: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · absadiki/subsai) …[dataclasses]], [[[[logging]]]] [[[[estructurado]]]], [[[[pruebas]]]] con [[pytest]], [[[[pruebas]]]] con [unittest]… - (nota · nazdridoy/kokoro-tts) …[[[CLI]]] con [[[argparse]]], [[[asyncio]]] / [[[funciones]]] [[[async]]], [[dataclasses]], [[[logging]]] [[[estructurado]]], [[[pruebas]]] con… 
- (nota · gpustack/vox-box) …[pytest]], [[[[pruebas]]]] con [unittest]… - (nota · nazdridoy/kokoro-tts) …[[[[CLI]]]] con [[[[argparse]]]], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], [[[dataclasses]]], [[[[logging]]]] [[[[estructurado]]]], [[[pruebas]… - (nota · vitalik/django-ninja) …[[argumento]]]] [[[[mutable]…
- (nota · django-commons/django-typer) …param) …y técnicas - [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]] - [[dataclasses]] - [[logging]] [[estructurado]] - [[[[pruebas]]]] con [[[[pytest]]]] - [[[[pruebas]]]] con [[unittest]]  ## Errores comunes encontrados - [[[[argumento]]]] [[[[mutable]]]] por [[[defecto]]] ([[[def]]… - (nota…
