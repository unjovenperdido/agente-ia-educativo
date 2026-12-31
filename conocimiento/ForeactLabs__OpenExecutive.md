# ForeactLabs/OpenExecutive

- Estrellas: 5934 · Licencia: Apache-2.0 · Puntuación: 83.84
- Calidad medida (docs, tipos, tests): 74.2/100
- Redacción del resumen: modelo (openai/gpt-oss-20b); (deducido) = el modelo lo supuso: no lo leyó en el README ni en el código

## Qué problema resuelve  
Open Executive busca simplificar la gestión ejecutiva al centralizar la toma de decisiones y la comunicación en una sola voz coherente. Permite a los líderes delegar aprobaciones, gestionar presupuestos y coordinar con equipos y sistemas corporativos (Slack, Google Workspace, Microsoft 365, Notion, Confluence, etc.) sin salir de sus herramientas habituales. Además, actúa como un “doble digital” que redacta correos en el estilo del usuario y envía automáticamente los que cumplen los criterios de aprobación.

## Cómo se usa  
El proyecto no expone puntos de entrada explícitos, pero el README muestra un script de conexión a Gmail:  

```bash
python scripts/connect-own-gmail.py
```  

Este script guarda las credenciales de la cuenta para que Open Executive pueda enviar correos en nombre del usuario. (El README no incluye más ejemplos de uso.)
(deducido: el ejemplo no aparece tal cual en el README)

## Cómo está organizado  
El repositorio se divide en varias carpetas:  
- **docker/** contiene scripts de configuración de contenedores.  
- **docs/** alberga la documentación y recursos visuales.  
- **evals/** incluye pruebas de evaluación y jueces.  
- **packages/** contiene la lógica principal, con submódulos **core/**, **extension/** y **ui/**.  
- **scripts/** ofrece utilidades de línea de comandos (conexión a Gmail/Outlook, exportación de OpenAPI, etc.).  
- **fixtures/** y **companies/** suministran datos de prueba.  

Los módulos públicos se describen en los docstrings de los archivos listados bajo “Módulos y API pública”.

## Qué se puede aprender  
El proyecto muestra cómo integrar múltiples agentes de IA especializados bajo una única voz ejecutiva, gestionar memoria episódica y programar tareas proactivas. También ilustra la construcción de una API con OpenAPI, la configuración de credenciales seguras para Gmail y Outlook, y la organización de pruebas de evaluación con Pytest. Además, se aprende a estructurar un repositorio con Docker, documentación y scripts de utilidad para facilitar la adopción y el despliegue.

## Patrones y técnicas
- CLI con argparse
- CLI con click
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 39 avisos (más frecuentes: EXE001 ×8, BLE001 ×7, RUF100 ×5)
- **bandit**: no disponible (salida demasiado grande)
- **radon**: 1591 bloques complejos (rango C o peor); la peor: _stream_agent_loop (packages/core/openexecutive/orchestrator/executive.py) con 455
- **vulture**: 239 elementos sin usar (variable ×238, import ×1)

## Experimentos (prueba y error)
- `unittest` → **sin_pruebas** (0.07s)
- `pytest` → **fail** (0.42s)
- `pytest+stub` → **fail** (0.42s)
- `import_smoke` → **ok** (0.04s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 455: difícil de probar y mantener.
- **sin_pruebas**: El ejecutor no encontró pruebas: el repo usa otra estructura o framework de pruebas.
- **importacion**: Un import falló: la versión de la librería no coincide con la que el repo espera.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · JoeanAmier/XHS-Downloader) …aiomonitor) …[[CLI]] con [argparse], [[CLI]] con [[click]], [[asyncio]] / [[funciones]] [[async]], cliente HTTP con requests, [[dataclasses]], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones…
- (nota · Auriti-Labs/geo-optimizer-skill) …[CLI] con [argparse], [CLI] con [click], [asyncio] / [funciones] [async], cliente HTTP con requests, [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y…
- (nota · oss-invisible/playwright_mcp) …Scrapling) …[[CLI]] con [[argparse]], [[CLI]] con [[click]], [[[asyncio]]] / [[[funciones]]] [[[async]]], cliente HTTP con requests, [[dataclasses]], [[[logging]]] [[[estructurado]]], [[[pruebas]]] con [[pytest]], [[[pruebas]]] con [unittest]… - (nota…
