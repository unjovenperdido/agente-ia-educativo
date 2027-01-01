# hect0x7/JMComic-Crawler-Python

- Estrellas: 8772 · Licencia: MIT · Puntuación: 84.9
- Calidad medida (docs, tipos, tests): 60.0/100
- Redacción del resumen: modelo (openai/gpt-oss-20b); (deducido) = el modelo lo supuso: no lo leyó en el README ni en el código

## Qué problema resuelve  
El proyecto ofrece una API de Python que permite acceder y descargar contenido de JMComic (禁漫天堂), tanto en su versión web como móvil. Proporciona funciones para obtener detalles de álbumes y capítulos, buscar obras, gestionar favoritos, comentarios y la cuenta del usuario, además de exportar los archivos descargados a PDF, ZIP, imágenes largas o metadatos.  

## Cómo se usa  
```python
from jmcomic import download_album, download_photo

download_album("[enlace omitido]

download_photo("[enlace omitido]
```
El README incluye tutoriales para usar la CLI (`jmcomic` y `jmv`), GitHub Actions y ejemplos de uso asíncrono.
(deducido: el ejemplo no aparece tal cual en el README)

## Cómo está organizado  
- **assets/**: documentación, imágenes y opciones de configuración.  
- **src/jmcomic/**: 20 módulos Python que implementan la lógica de la API, CLI y plugins.  
- **tests/**: 34 pruebas unitarias que cubren la funcionalidad principal.  
- **usage/**: scripts de benchmarking y utilidades auxiliares.  
- **punto de entrada**: comandos `jmcomic` y `jmv` que invocan `jmcomic.cli:main` y `jmcomic.cli:view_main`.  

## Qué se puede aprender  
- Diseño de una API síncrona y asíncrona con `asyncio`.  
- Uso de `argparse` para crear interfaces de línea de comandos.  
- Implementación de plugins extensibles (p. ej., barra de progreso, exportación de favoritos).  
- Estrategias de descarga concurrente y manejo de errores.  
- Técnicas de prueba con `unittest` y benchmarking de rendimiento.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- logging estructurado
- pruebas con unittest

## Errores comunes encontrados
- argumento mutable por defecto (def f(x=[])): 1 vez/veces

## Herramientas de análisis estático
- **ruff**: 477 avisos (más frecuentes: I001 ×77, UP045 ×55, UP006 ×49)
- **bandit**: 113 problemas (alta 18, media 17, baja 78); reglas: B105 ×30, B311 ×14, B108 ×10
- **radon**: 44 bloques complejos (rango C o peor); la peor: parse_metadata_opf (src/jmcomic/jm_metadata.py) con 53
- **vulture**: 7 elementos sin usar (variable ×6, import ×1)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 18 problema(s) de severidad alta: 113 problemas (alta 18, media 17, baja 78); reglas: B105 ×30, B311 ×14, B108 ×10
- **complejidad**: Función con complejidad ciclomática 53: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · absadiki/subsai) …[argparse], [logging] [estructurado], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con [argparse] - [logging] [estructurado] - [pruebas] con [unittest]  ## Errores comunes encontrados - [argumento] [mutable] por [defecto]…
- (nota · gpustack/vox-box) …[unittest]]… - (nota · nazdridoy/kokoro-tts) …[[[[CLI]]]] con [[[[argparse]]]], [[[[asyncio]]]] / [[[[funciones]]]] [[[[async]]]], [[dataclasses]], [[[[logging]]]] [[[[estructurado]]]], [[[pruebas]… - (nota · vitalik/django-ninja) …[[argumento]]]] [[[[mutable]]]] por [[[[defecto]]]] ([[def…
- (nota · wkaisertexas/tiktok-uploader) …[logging]] [[estructurado]], [[pruebas]] con [[unittest]].  ## Patrones y técnicas - [[CLI]] con [[argparse]] - [[logging]] [[estructurado]] - [[pruebas]] con [[unittest]]  ## Errores comunes encontrados - [[argumento]] [[mutable]] por [[defecto]] ([def…
