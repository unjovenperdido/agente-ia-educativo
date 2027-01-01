# kellyjonbrazil/jc

- Estrellas: 8724 · Licencia: MIT · Puntuación: 92.52
- Calidad medida (docs, tipos, tests): 68.3/100
- Redacción del resumen: modelo (openai/gpt-oss-20b); (deducido) = el modelo lo supuso: no lo leyó en el README ni en el código

## Qué problema resuelve  
`jc` es una herramienta de línea de comandos que convierte datos en formato JSON a otros formatos legibles (CSV, XML, YAML, etc.). El repositorio incluye la versión empaquetada como *snap*, lo que facilita su instalación y uso en sistemas que soportan Snapcraft. Además, permite la extensión mediante plugins que se colocan en `~/.local/share/jc` y se conectan a la interfaz `dot-jc-plugins`.

## Cómo se usa  
1. Instala Snapcraft y Snapd.  
2. Clona el repositorio y cambia a la rama `snap-support`.  
3. Inicializa LXD y construye el paquete Snap:  
   ```bash
   $ git clone https://github.com/kellyjonbrazil/jc
   $ cd jc
   $ git checkout snap-support
   $ lxd init --auto
   $ snapcraft
   ```
4. Instala el Snap localmente:  
   ```bash
   $ snap install --dangerous ./jc_*_amd64.snap
   ```
5. Para usar un plugin, colócalo en `~/.local/share/jc` y conecta la interfaz:  
   ```bash
   $ snap connect jc:dot-jc-plugins snapd
   ```

## Cómo está organizado  
- **completions/** – scripts de autocompletado (ej. `jc_xonsh_completion.py`). (deducido: no aparece en el repositorio)
- **docs/** – documentación generada y ejemplos.  
- **jc/** – núcleo de la aplicación con 329 archivos `.py`, incluyendo el módulo `__main__` y la API pública.  
- **man/** – páginas de manual.  
- **snap/** – archivos de configuración de Snap.  
- **templates/** – plantillas para generación de documentación y man.  
- **tests/** – 275 pruebas unitarias y archivos de soporte.  
- Archivos de configuración y scripts de construcción (`build-completions.py`, `build-package.sh`, `setup.py`, etc.).

## Qué se puede aprender  
- Cómo empaquetar una aplicación Python como Snap y gestionar interfaces.  
- Estructura de un proyecto Python grande con generación automática de documentación y pruebas.  
- Uso de plugins en un entorno Snap mediante la interfaz `dot-jc-plugins`.  
- Técnicas de construcción de paquetes y despliegue local con `snap install --dangerous`.

## Patrones y técnicas
- pruebas con unittest

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 5196 avisos (más frecuentes: UP006 ×1614, RUF012 ×1191, I001 ×612)
- **bandit**: 172 problemas (alta 7, media 52, baja 113); reglas: B105 ×58, B110 ×39, B108 ×30
- **radon**: 293 bloques complejos (rango C o peor); la peor: parse (jc/parsers/rsync_s.py) con 74
- **vulture**: 6 elementos sin usar (import ×3, variable ×3)

## Experimentos (prueba y error)
- `unittest` → **timeout** (20.0s)
- `pytest` → **fail** (0.0s)
- `import_smoke` → **fail** (0.4s)
- `import_smoke+stub` → **fail** (0.4s)
- `import_smoke+stub` → **fail** (0.4s)
- `compileall` → **ok** (0.7s)

## Qué aprendí
- **timeout**: Superó 20.03s: probablemente un bucle infinito, espera de entrada del usuario o proceso demasiado lento.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **correccion**: Se creó un stub para 'jinja2' y se reintentó: resultado fail.
- **correccion**: Se creó un stub para 'yapf' y se reintentó: resultado fail.
- **desconocido**: Fallo no clasificado; revisar la salida guardada en el historial de experimentos.
- **exito**: La estrategia 'compileall' pasó (fuerza 0.3).
