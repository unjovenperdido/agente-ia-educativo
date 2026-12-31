# scrapy/scrapy

- Estrellas: 65919 · Licencia: BSD-3-Clause · Puntuación: 98.73
- Calidad medida (docs, tipos, tests): 61.6/100
- Redacción del resumen: modelo (openai/gpt-oss-20b); (deducido) = el modelo lo supuso: no lo leyó en el README ni en el código

## Qué problema resuelve  
Scrapy es un framework de web scraping que permite extraer datos estructurados de sitios web de forma rápida y fiable. Proporciona una arquitectura de motor de crawling, middlewares, pipelines y extensiones que facilitan la construcción de spiders, la gestión de peticiones HTTP y el procesamiento de respuestas.

## Cómo se usa  
Para instalarlo basta con ejecutar:  
```bash
pip install scrapy
```  
El README no incluye un fragmento de código de ejemplo de un spider, por lo que no se puede proporcionar uno.  

## Cómo está organizado  
El repositorio se divide en varias carpetas principales:  
- **docs/** – documentación y ejemplos de uso.  
- **extras/** – utilidades adicionales, como el spider `QPSSpider` que mide el rendimiento de QPS.  
- **scrapy/** – núcleo del framework, con submódulos como `core`, `spidermiddlewares`, `pipelines`, `selector`, `settings`, entre otros.  
- **tests/** – pruebas unitarias y de integración que cubren la mayoría de los componentes.  

El punto de entrada de la línea de comandos es `scrapy.cmdline:execute`, y también se puede ejecutar como módulo con `scrapy/__main__.py`.

## Qué se puede aprender  
- La arquitectura de un framework de crawling basado en Python y asyncio.  
- El uso de middlewares y pipelines para procesar peticiones y respuestas.  
- La integración de pruebas con pytest y unittest dentro de un proyecto de código abierto.  
- La organización de un proyecto grande con documentación, ejemplos y utilidades externas.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 6 vez/veces

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 7056 problemas (alta 16, media 26, baja 7014); reglas: B101 ×6874, B105 ×52, B311 ×30
- **radon**: 106 bloques complejos (rango C o peor); la peor: test_get (tests/test_settings/__init__.py) con 36
- **vulture**: 40 elementos sin usar (variable ×36, import ×4)

## Experimentos (prueba y error)
- `unittest` → **fail** (1.0s)
- `unittest+stub` → **fail** (0.9s)
- `unittest+stub` → **fail** (0.9s)
- `import_smoke` → **fail** (0.1s)
- `import_smoke+stub` → **fail** (0.1s)
- `import_smoke+stub` → **fail** (0.1s)
- `compileall` → **ok** (0.7s)
- `pytest` → **fail** (0.2s)
- `pytest+stub` → **fail** (0.2s)
- `pytest+stub` → **fail** (0.2s)

## Qué aprendí
- **correccion**: Se creó un stub para 'w3lib' y se reintentó: resultado fail.
- **correccion**: Se creó un stub para 'w3lib' y se reintentó: resultado fail.
- **dependencias**: Falta el módulo 'w3lib.url'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **correccion**: Se creó un stub para 'w3lib' y se reintentó: resultado fail.
- **correccion**: Se creó un stub para 'w3lib' y se reintentó: resultado fail.
- **dependencias**: Falta el módulo 'w3lib.url'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **correccion**: Se creó un stub para 'twisted' y se reintentó: resultado fail.
- **correccion**: Se creó un stub para 'twisted' y se reintentó: resultado fail.
- **dependencias**: Falta el módulo 'twisted.web'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
