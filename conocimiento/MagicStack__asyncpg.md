# MagicStack/asyncpg

- Estrellas: 8144 · Licencia: Apache-2.0 · Puntuación: 86.62
- Calidad medida (docs, tipos, tests): 45.6/100
- Redacción del resumen: modelo (openai/gpt-oss-20b); (deducido) = el modelo lo supuso: no lo leyó en el README ni en el código

## Qué problema resuelve  
asyncpg es una librería cliente de PostgreSQL diseñada para Python/asyncio. Proporciona una implementación eficiente y limpia del protocolo binario de PostgreSQL, permitiendo a los desarrolladores interactuar con la base de datos de forma asíncrona sin la sobrecarga de bibliotecas tradicionales. Su objetivo es ofrecer un rendimiento superior (≈5 × más rápido que psycopg3) y exponer directamente las características del servidor, como sentencias preparadas, cursores desplazables y tipos de datos personalizados.

## Cómo se usa  
```python
import asyncio
import asyncpg

async def run():
    conn = await asyncpg.connect(user='user', password='password',
                                 database='database', host='127.0.0.1')
    values = await conn.fetch('SELECT * FROM mytable WHERE id = $1', 10)
    await conn.close()

asyncio.run(run())
```
El ejemplo muestra la conexión, ejecución de una consulta parametrizada y cierre de la conexión. (El README no incluye más ejemplos.)

## Cómo está organizado  
El código fuente se encuentra en el paquete `asyncpg`, compuesto por 22 archivos `.py`.  
- `asyncpg/` contiene la lógica principal: manejo de conexiones (`Connection`), recursos (`ConnectionResource`), cursores (`Cursor`, `CursorIterator`) y utilidades de protocolo (`pgproto`, `protocol`).  
- `exceptions/` agrupa las excepciones específicas de la librería.  
- `docs/` y `tests/` albergan la documentación y los casos de prueba.  
- `tools/` incluye scripts auxiliares.  
El proyecto también incluye archivos de configuración (`pyproject.toml`, `setup.py`, `.flake8`, etc.) y recursos estáticos (`performance.png`).

## Qué se puede aprender  
- **Diseño de clientes asíncronos**: la librería muestra cómo integrar `asyncio` con el protocolo binario de PostgreSQL.  
- **Manejo de tipos complejos**: se demuestra la codificación/decodificación automática de tipos compuestos y arrays.  
- **Estructura de paquetes Python**: la organización en submódulos (`pgproto`, `protocol`, `exceptions`) facilita la mantenibilidad y la extensión.  
- **Pruebas y benchmarking**: los tests y la imagen de rendimiento ilustran buenas prácticas para medir y validar el rendimiento de una librería de base de datos.

## Patrones y técnicas
- CLI con argparse
- asyncio / funciones async
- cliente HTTP con requests
- logging estructurado
- pruebas con unittest

## Errores comunes encontrados
- uso de eval/exec (riesgo de seguridad): 3 vez/veces
- argumento mutable por defecto (def f(x=[])): 4 vez/veces

## Herramientas de análisis estático
- **ruff**: 453 avisos (más frecuentes: UP032 ×161, I001 ×34, UP045 ×25)
- **bandit**: 99 problemas (alta 0, media 13, baja 86); reglas: B105 ×37, B311 ×17, B603 ×13
- **radon**: 19 bloques complejos (rango C o peor); la peor: _parse_connect_dsn_and_args (asyncpg/connect_utils.py) con 198
- **vulture**: 6 elementos sin usar (variable ×6)

## Experimentos (prueba y error)
- `import_smoke` → **fail** (0.12s)
- `compileall` → **ok** (0.17s)
- `pytest` → **fail** (0.57s)
- `unittest` → **fail** (2.42s)

## Qué aprendí
- **complejidad**: Función con complejidad ciclomática 198: difícil de probar y mantener.
- **dependencias**: Falta el módulo 'asyncpg.protocol.protocol'. El repo requiere instalar dependencias (requirements.txt/pyproject). Sin red no se instalan: se probó con un stub.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
- **dependencias**: Las pruebas no se pudieron importar: faltan dependencias del repo o necesita instalarse (revisar pyproject/requirements).
- **pruebas**: Una prueba falló: el comportamiento no coincide con lo esperado (bug o versión distinta).

## Recuerdos relacionados (de repos anteriores)
- (nota · pytest-dev/pytest) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], dataclasses, [logging] [estructurado], [pruebas] con pytest, [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
- (nota · healthchainai/HealthChain) …[CLI] con [argparse], [asyncio] / [funciones] [async], [cliente] [HTTP] con [requests], dataclasses, [logging] [estructurado], [pruebas] con pytest, [pruebas] con [unittest].  ## Patrones y técnicas - [CLI] con…
- (nota · ravikiranvm/aws-finops-dashboard) …[HTTP]]… - (nota · pytest-dev/pytest) …[[CLI]] con [[argparse]], [asyncio] / [funciones] [async], [[cliente]] [[HTTP]] con [[requests]], dataclasses, [logging] [estructurado], [pruebas] con pytest, [pruebas] con [unittest]…
