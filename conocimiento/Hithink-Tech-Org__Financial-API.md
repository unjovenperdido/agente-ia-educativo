# Hithink-Tech-Org/Financial-API

- Estrellas: 7920 · Licencia: MIT · Puntuación: 92.29
- Calidad medida (docs, tipos, tests): 64.6/100
- Redacción del resumen: modelo (openai/gpt-oss-20b); (deducido) = el modelo lo supuso: no lo leyó en el README ni en el código

## Qué problema resuelve  
El repositorio ofrece una capa de acceso unificada a los datos financieros oficiales de 同花顺 (i.e., “Tonghuashun”). Permite a agentes de IA, investigadores cuantitativos y desarrolladores de aplicaciones consultar precios, finanzas, eventos y otros indicadores de mercado de manera programática, sin depender de APIs externas o de scraping. Además, incluye herramientas para exportar datos en lote y mantener un historial local con DuckDB, facilitando análisis históricos y back‑testing.

## Cómo se usa  
El proyecto se organiza en varios sub‑repositorios: un CLI (`hithink-finance-cli/`), un SDK Python (`python/`), documentación de la API (`docs/`), y Skills para DeepSeek Harness (`skills/`).  
Para usar la herramienta de línea de comandos, primero se instala con npm (Node.js ≥ 22.13) y luego se ejecuta `hithink-finance-cli` para consultar datos.  
Ejemplo de uso (máximo 8 líneas de código) tomado del README:  

```bash

npm i -g hithink-finance-cli

hithink-finance-cli query --symbol AAPL --field close
```

Si se prefiere el SDK Python, basta con instalar el paquete y usar la función `marketdb` para obtener datos históricos:  

```python
from python.marketdb import marketdb
df = marketdb(symbol="AAPL", start="2023-01-01", end="2023-12-31")
print(df.head())
```
(deducido: el ejemplo no aparece tal cual en el README)

## Cómo está organizado  
El árbol de directorios refleja los distintos modos de interacción:

- **`hithink-finance-cli/`**: CLI con `argparse`, scripts de migración y pruebas unitarias.  
- **`python/`**: SDK Python, con sub‑paquetes `marketdb`, `toolkit`, `tools` y ejemplos de notebooks.  
- **`docs/`**: Documentación de la API REST y MCP, con archivos Markdown que describen parámetros y respuestas.  
- **`skills/`**: Skills independientes para DeepSeek Harness, cada uno con su propio archivo `SKILL.md`.  
- **`dsh-plugins/`**: Plugins para DeepSeek Harness que permiten visualizar datos y crear dashboards.  
- **`examples/`**: Scripts y prompts reutilizables para inspirar usos concretos.  
- **`scripts/`**: Scripts auxiliares, por ejemplo `sync_api_docs.py` que genera documentación estática.  

El repositorio también incluye archivos de configuración (`.env.example`), pruebas (`tests/`), y un changelog.

## Qué se puede aprender  
- **Diseño de un SDK multi‑lenguaje**: cómo estructurar un proyecto que ofrezca tanto un CLI como un SDK Python, manteniendo coherencia en la API.  
- **Gestión de datos financieros**: técnicas para exportar datos en lote, sincronizar con DuckDB y manejar versiones de datos históricos.  
- **Documentación automática**: el script `sync_api_docs.py` muestra cómo generar documentación Markdown a partir de especificaciones REST/MCP, validando enlaces y creando navegación.  
- **Integración con agentes de IA**: los Skills para DeepSeek Harness ilustran cómo exponer funcionalidades de datos financieros a agentes conversacionales.  
- **Pruebas y CI**: la presencia de pruebas unitarias y de integración en ambos lenguajes demuestra buenas prácticas de calidad de código.

## Patrones y técnicas
- CLI con argparse
- cliente HTTP con requests
- dataclasses
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 190 avisos (más frecuentes: I001 ×37, FURB167 ×37, B008 ×30)
- **bandit**: 453 problemas (alta 0, media 10, baja 443); reglas: B101 ×429, B608 ×10, B603 ×5
- **radon**: 41 bloques complejos (rango C o peor); la peor: render (scripts/sync_api_docs.py) con 51
- **vulture**: 1 elementos sin usar (variable ×1)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.1s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 51: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).
