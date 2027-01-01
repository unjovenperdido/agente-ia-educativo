# dynaconf/dynaconf

- Estrellas: 4342 · Licencia: MIT · Puntuación: 82.96
- Calidad medida (docs, tipos, tests): 52.2/100
- Redacción del resumen: modelo (openai/gpt-oss-20b); (deducido) = el modelo lo supuso: no lo leyó en el README ni en el código

## Qué problema resuelve  
dynaconf ofrece una solución completa para la gestión de configuraciones en aplicaciones Python. Permite definir valores por defecto, validar y parsear tipos, proteger secretos, y sobreescribir configuraciones mediante variables de entorno o archivos `.env`. Además, soporta múltiples formatos (toml, yaml, json, ini, py) y almacenes externos como Hashicorp Vault o Redis, lo que facilita la adopción de la filosofía 12‑factor en proyectos de cualquier tamaño.

## Cómo se usa  
```bash

pip install dynaconf

dynaconf init -f toml

from dynaconf import settings
print(settings.SITE_NAME)
```
El comando `dynaconf init` crea `config.py`, `settings.toml` y `.secrets.toml`.  
Para leer una clave directamente desde la línea de comandos se puede usar el CLI:  
```bash
dynaconf get SITE_NAME
```
(deducido: el ejemplo no aparece tal cual en el README)

## Cómo está organizado  
El código se distribuye en varios paquetes:  
- `dynaconf/` contiene la lógica principal (`settings.py`, `core.py`, `loaders/`, `strategies/`, `utils/`).  
- `dynaconf/contrib/` alberga extensiones para frameworks como Django y Flask.  
- `dynaconf/loaders/` implementa los cargadores de archivos y fuentes externas.  
- `dynaconf/strategies/` gestiona la lógica de sobreescritura de valores.  
- `dynaconf/utils/` provee funciones auxiliares (p. ej. `split_vars`, `read_file_in_root_directory`).  
El CLI se encuentra en `dynaconf/cli.py` y expone comandos como `init`, `get`, `write`, `validate`. Los tests se organizan en `tests/` y `tests_functional/`, cubriendo tanto la API como el comportamiento de la CLI.

## Qué se puede aprender  
- **Gestión de configuraciones**: cómo estructurar y cargar configuraciones de forma segura y flexible.  
- **Diseño de CLI**: uso de `argparse` y `click` para crear herramientas de línea de comandos.  
- **Patrones de carga**: implementación de estrategias de sobreescritura y validación de datos.  
- **Extensibilidad**: cómo añadir soporte para nuevos formatos o almacenes externos mediante loaders y estrategias.  
- **Testing**: ejemplos de pruebas unitarias y funcionales con `pytest` y `unittest`.  
- **Hooks y callbacks**: mecanismo de `hookable` que permite ejecutar código antes y después de obtener valores de configuración.

## Patrones y técnicas
- CLI con argparse
- CLI con click
- cliente HTTP con requests
- dataclasses
- logging estructurado
- pruebas con pytest
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 1 vez/veces
- except: sin tipo (oculta errores): 10 vez/veces

## Herramientas de análisis estático
- **ruff**: 330 avisos (más frecuentes: RUF100 ×125, B018 ×45, RUF012 ×42)
- **bandit**: 2683 problemas (alta 7, media 14, baja 2662); reglas: B101 ×2482, B105 ×132, B110 ×15
- **radon**: 206 bloques complejos (rango C o peor); la peor: loads (dynaconf/vendor/toml/decoder.py) con 144
- **vulture**: 74 elementos sin usar (variable ×65, import ×9)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.62s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 7 problema(s) de severidad alta: 2683 problemas (alta 7, media 14, baja 2662); reglas: B101 ×2482, B105 ×132, B110 ×15
- **complejidad**: Función con complejidad ciclomática 144: difícil de probar y mantener.
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (nota · Auriti-Labs/geo-optimizer-skill) …[CLI] con [argparse], [CLI] con [click], asyncio / funciones async, [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y…
- (nota · Teichlab/celltypist) …[CLI]] con [[click]], asyncio / funciones async, [[cliente]] [[HTTP]] con [[requests]], [dataclasses], [[logging]] [[estructurado]], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [[CLI]] con…
- (nota · peternaame-boop/ytm-player) …[CLI] con [click], asyncio / funciones async, [cliente] [HTTP] con [requests], [dataclasses], [logging] [estructurado], [pruebas] con [pytest], [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
