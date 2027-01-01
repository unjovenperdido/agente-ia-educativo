# jdepoix/youtube-transcript-api

- Estrellas: 8733 · Licencia: MIT · Puntuación: 91.42
- Calidad medida (docs, tipos, tests): 58.6/100
- Redacción del resumen: modelo (openai/gpt-oss-20b); (deducido) = el modelo lo supuso: no lo leyó en el README ni en el código

## Qué problema resuelve  
El proyecto ofrece una API de Python que permite obtener los subtítulos o transcripciones de un vídeo de YouTube. Funciona tanto con subtítulos generados automáticamente como con los creados por el autor, y admite la traducción de los mismos. No requiere un navegador sin cabeza, evitando así las dependencias de Selenium u otros frameworks similares.

## Cómo se usa  
```python
from youtube_transcript_api import YouTubeTranscriptApi

transcript = YouTubeTranscriptApi.get_transcript('dQw4w9WgXcQ')
print(transcript[0]['text'])
```
El ejemplo muestra la llamada básica a `get_transcript` con el identificador del vídeo. (El README no incluye más ejemplos; se puede consultar la documentación de la clase `YouTubeTranscriptApi` para opciones adicionales.)
(deducido: el ejemplo no aparece tal cual en el README)

## Cómo está organizado  
El paquete principal `youtube_transcript_api` contiene 15 módulos Python que implementan la lógica de la API, la gestión de errores y la generación de formatos de salida.  
- `__main__.py` expone el comando `youtube_transcript_api` y la clase `YouTubeTranscriptCli`.  
- `YouTubeTranscriptApi` es la interfaz pública que encapsula las peticiones HTTP y el procesamiento de la respuesta.  
- Se definen numerosas excepciones (`CouldNotRetrieveTranscript`, `VideoUnavailable`, etc.) para describir los distintos fallos que pueden ocurrir.  
- Los formateadores (`PrettyPrintFormatter`, `JSONFormatter`, `TextFormatter`, `SRTFormatter`, `WebVTTFormatter`) permiten exportar la transcripción en varios formatos.  
- `FormatterLoader` gestiona la carga dinámica de formateadores.  
- Los tests se encuentran en la carpeta `test/`, usando `pytest` y `unittest`.  
- El proyecto utiliza `requests` para las peticiones HTTP y `dataclasses` para las estructuras de datos.

## Qué se puede aprender  
- **Diseño de API robusta**: manejo de errores específicos y excepciones personalizadas.  
- **Consumo de servicios web**: uso de `requests` sin navegador, con soporte para cookies y proxies.  
- **Formato de salida**: implementación de formateadores abstractos y su extensión a SRT, WebVTT, JSON, etc.  
- **Pruebas unitarias y de integración**: organización de tests con `pytest` y `unittest`.  
- **CLI con argparse**: creación de una interfaz de línea de comandos que delega en la API.  
- **Manejo de dependencias**: uso de `poetry` y `pyproject.toml` para la gestión de paquetes.

## Patrones y técnicas
- CLI con argparse
- cliente HTTP con requests
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 125 avisos (más frecuentes: UP006 ×35, SIM905 ×35, UP035 ×13)
- **bandit**: 19 problemas (alta 0, media 0, baja 19); reglas: B101 ×9, B106 ×7, B404 ×1
- **radon**: 2 bloques complejos (rango C o peor); la peor: run (youtube_transcript_api/_cli.py) con 14
- **vulture**: 0 elementos sin usar

## Experimentos (prueba y error)
- `pytest` → **fail** (0.8s)
- `import_smoke` → **ok** (0.2s)

## Qué aprendí
- **pruebas**: Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).
