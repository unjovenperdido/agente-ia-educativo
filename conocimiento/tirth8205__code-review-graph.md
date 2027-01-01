# tirth8205/code-review-graph

- Estrellas: 33195 · Licencia: MIT · Puntuación: 91.65
- Calidad medida (docs, tipos, tests): 57.5/100
- Redacción del resumen: modelo (openai/gpt-oss-20b); (deducido) = el modelo lo supuso: no lo leyó en el README ni en el código

## Qué problema resuelve  
El proyecto crea un **grafo de conocimiento de código** local que permite a herramientas de IA de programación, compatibles con el Modelo de Contexto de Protocolo (MCP), obtener un contexto preciso para la revisión de código. El grafo almacena relaciones entre archivos, clases, funciones y dependencias, y ofrece análisis de la estructura del código, como hubs, puentes, ciclos de importación y brechas de conocimiento.

## Cómo se usa  
El comando principal es `code-review-graph`.  
Ejemplo (tomado del README):

```bash
code-review-graph build
```

Este comando construye el grafo a partir del código fuente del proyecto.  
(El README no incluye otro fragmento de código.)
(deducido: el ejemplo no aparece tal cual en el README)

## Cómo está organizado  
- **code_review_graph/** – paquete principal con módulos públicos (`analysis`, `build_state`, `build_summary`, `changes`, etc.).  
- **docs/** – documentación adicional (FAQ, comandos, etc.).  
- **tests/** – pruebas unitarias y de integración.  
- **scripts/** – utilidades de línea de comandos auxiliares.  
- **skills/** – sub‑paquetes que agrupan funcionalidades específicas (p. ej. `build-graph`, `review-pr`).  
- **hooks/**, **evaluate/**, **diagrams/** – carpetas auxiliares para evaluaciones y visualizaciones.  
- **action.yml** – configuración de GitHub Action.  
- **pyproject.toml** – configuración de empaquetado y dependencias.  
- **.mcp.json** – configuración de MCP.  

## Qué se puede aprender  
- Cómo estructurar un proyecto Python con CLI, módulos públicos y pruebas.  
- Técnicas de análisis de grafos para detectar hubs, puentes y ciclos de importación.  
- Métodos para registrar y verificar el estado de una construcción incremental.  
- Uso de `argparse` y `asyncio` en una herramienta de línea de comandos.  
- Implementación de un servidor MCP para compartir contexto de código con IA.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 0 avisos
- **bandit**: 20292 problemas (alta 5, media 127, baja 20160); reglas: B101 ×19394, B603 ×359, B607 ×227
- **radon**: 809 bloques complejos (rango C o peor); la peor: query_graph (code_review_graph/tools/query.py) con 212
- **vulture**: 51 elementos sin usar (variable ×51)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.1s)

## Qué aprendí
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).
