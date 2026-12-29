# ESTADO del proyecto

Revisado el 27-dic-2026 en la rama `revision-seguridad` (parte de `main` en `04c6dcf`; `main` no se ha tocado). Todo lo que aquí figura como «comprobado» se ejecutó en esta revisión; lo demás se dice explícitamente.

## 1. Qué hace y cuál es la meta

**Meta:** una IA gratuita, educativa y autónoma que corre sin pagar nada, aprende programación estudiando repositorios públicos de GitHub y pueda usarse como asistente («una IA como Claude, pero gratis y con límites»), en la nube de GitHub, en Linux, en Android y en el navegador, y a futuro en un servidor local propio y aislado.

**Qué hace hoy (núcleo en Python, solo biblioteca estándar, ~4.500 líneas en 32 módulos):**
- **Aprendizaje autónomo:** elige temas (bandidos), busca repos con la API REST de GitHub, los puntúa (estrellas, actividad, licencia, claridad), los analiza con plugins estáticos, ejecuta sus pruebas en un sandbox con límites, registra fallos y lecciones, y escribe notas en Markdown. El estado vive en SQLite (sobrevive a reinicios).
- **Asistente (bucle ReAct):** herramientas (buscar en web, leer URL protegida contra SSRF, archivos confinados, ejecutar Python aislado, memoria, documentos, imágenes/audio/video), guarda anti-bucles, escáner de inyección, compresión de contexto, memoria de hechos. Ideas tomadas de OpenJarvis (Apache-2.0).
- **Enrutador de dos niveles y revisor** (ideas de NVIDIA Switchyard, Apache-2.0): modelo barato por defecto, modelo capaz solo cuando hay problemas.
- **Escuela:** 15 ejercicios con pruebas ocultas para enseñarle a programar al modelo.
- **Modo sin modelo:** calcula, da la hora, recuerda y busca en tus documentos; no razona.
- **Mantenimiento («sueño»):** olvida lo propio sin uso, duplicados y excedentes; nunca toca documentos ni hechos de la persona. *(Sin subir, ver §3.)*
- **Presentaciones:** app local de Linux (`.deb`/`.pyz`, panel en `127.0.0.1` con token), app Android (Java), versión web de un solo archivo.

## 2. Qué funciona hoy y cómo lo comprobé

| Componente | Evidencia (hoy) |
|---|---|
| Núcleo Python (agente, asistente, memoria, sandbox, escuela, panel, enrutador, modo sin modelo, mantenimiento) | `python3 tests/test_agente.py` → **155 pruebas, todas OK** (131 en `main` + 7 de mantenimiento + 17 de aislamiento y red, estas 24 solo en esta rama). Python 3.13. |
| Resistencia a fallos (formato JSON roto, 429, servidor caído, bucles, inyección, DNS rebinding, contexto largo, ahorro de cupo) | `python3 tests/simulador.py` → 9 de 9 escenarios ✅. Los 8 primeros ejecutan código real contra un servidor de modelo falso; el 9 usa tareas sintéticas con supuestos. |
| Lógica de la versión web | `node web/prueba_nucleo.js` → OK. La interfaz se probó el 24-dic con Chromium sin pantalla (Playwright) y un modelo simulado; **no se repitió hoy** y ese script no está en el repositorio. |
| CLI en carpeta temporal (`--mantenimiento`, `--simulate --cycles 2`, `--tarea "cuánto es 6*7"` sin modelo) | Ejecutadas hoy: terminan bien; la última responde `6*7 = 42`. |
| Integración continua | Flujo «Pruebas»: verde en `04c6dcf` (la rama actual). Estuvo en rojo en `9739a98` por una prueba desactualizada que yo subí; se corrigió en el commit siguiente. |
| Flujo en la nube «Agente educativo» | Último resultado: verde (`94d5f74`, 26-dic). **No comprobé si usó un modelo**: verde solo significa que no falló. |
| Releases | Existen `v0.1.0`, `v0.2.0` (Linux) y `android-v0.1.0`, `android-v0.2.0`. El APK compila y se firma en CI. |
| Unidad systemd nueva | `systemd-analyze verify` solo se queja de que `/usr/bin/agente-ia` no existe en esta máquina (esperado). `systemd-analyze security --offline`: 3,9 «OK». El instalador pasa `bash -n` y su modo `SIMULAR=1`. **Nunca se ejecutó en un sistema real.** |

## 3. Qué está incompleto o roto

**Roto**
- **Flujo «Web» falla siempre** (falla en el paso `configure-pages`). Casi seguro porque GitHub Pages no está activado; no leí el mensaje exacto. Solo puede arreglarlo el dueño del repositorio (Settings → Pages → Source: GitHub Actions): el proxy de esta sesión bloquea esa API.

**Sin terminar / sin subir (cambios locales sin commit)**
- Esta rama (pendiente de tu revisión y de unirla): modo servidor y olvido, y ejecución de código solo con aislamiento verificado (`agente_ia/aislamiento.py`, `sandbox.py`). Detalle en el diff.
- Modo servidor y olvido: `agente_ia/mantenimiento.py`, `packaging/agente-ia.service`, `packaging/instalar_servidor.sh`, cambios en `agent.py`, `config.py`, `db.py`, `memory.py` (flag `--bwrap`, gancho de mantenimiento/Escuela/PAUSA en el bucle) y 7 pruebas nuevas.
- Falta `SERVIDOR.md`, el enlace en el README y pruebas del `.service`/instalador. El gancho de mantenimiento dentro del bucle continuo solo se probó por separado, no durante 25 ciclos seguidos.
- No se implementó la consolidación por resúmenes con modelo: hoy solo olvida, quita duplicados y aplica un tope. Los pesos del modelo no cambian nunca; lo que se renueva es memoria y datos.
- `deploy/agente.service` (servicio de usuario antiguo) y `packaging/agente-ia.service` (servidor) se solapan.

**Nunca validado**
- **Ninguna ruta con un modelo real** (Ollama, Grok, Groq…). Todo se probó con modelos simulados. Los nombres de modelos y URLs de proveedores salen de memoria o de fuentes de terceros.
- La `.deb` nunca se instaló en un Linux real; el aislamiento con `bubblewrap` no se pudo probar (no está instalado aquí; el nivel Landlock sí); Android 0.2.0 no se vio en un teléfono. La `.deb` exige Python ≥ 3.11 (Mint 21 trae 3.10).

**Desfasado**
- Las versiones publicadas (`v0.2.0`, `android-v0.2.0`, del 24-dic) son anteriores al enrutador, al modo sin modelo y a varios cambios de la revisión. Conviene esperar a la 0.3.0 antes de recomendarlas.

**Limitaciones conocidas** (detalle en `LIMITACIONES.md`)
- Android sin enrutador, revisor ni documentos y con clave de firma temporal (hay script para crear la permanente; falta que la use el dueño).
- La versión web no lee páginas ni busca en DuckDuckGo (CORS).
- 23 avisos de tipos de mypy sin corregir; algún `ResourceWarning` bajo `-X dev`.
- Residuos locales ignorados por git: `dist/` (compilación 0.1.0 vieja) y `agente_ia/.mypy_cache/`.

## 4. Estructura de carpetas

```
agente-ia-educativo/
├── agente_ia/            Núcleo Python (33 módulos)
│   ├── agent.py            CLI y bucle continuo (ciclos, pausa, mantenimiento)
│   ├── config.py           Configuración y variables de entorno
│   ├── db.py               SQLite + FTS5 (estado, memoria, metadatos de uso)
│   ├── github_client.py    API REST de GitHub con límites
│   ├── scoring.py, topics.py, planner.py   Selección de repos y temas (bandidos)
│   ├── analyzer.py, plugins.py, deps.py    Análisis estático y dependencias seguras
│   ├── sandbox.py          Ejecución con límites y aislamiento verificado (aislamiento.py: Landlock o bwrap)
│   ├── llm.py, enrutador.py   Cliente de modelos (Ollama/OpenAI-compatible), reintentos, enrutador y revisor
│   ├── asistente.py, razonamiento.py, basico.py   Asistente ReAct, guardas, modo sin modelo
│   ├── memory.py, documentos.py, conversaciones.py, mantenimiento.py   Memoria, documentos, chats, olvido
│   ├── multimodal.py       Imagen, audio y video
│   ├── curriculo.py, escuela.py, fixer.py, skills.py   Enseñanza y arreglos automáticos
│   ├── app.py              Panel local (127.0.0.1 + token)
│   └── digest.py, journal.py, dashboard.py, bench.py, capabilities.py   Informes y utilidades
├── tests/                test_agente.py (155), test_android.py, simulador.py, referencias.py
├── web/                  Versión web: plantilla.html + nucleo.js → index.html (construir.py)
├── android/              App Java, Gradle, pruebas de lógica pura, script de clave de firma
├── packaging/            build.py (.deb/.pyz), icono, servicio y instalador de servidor
├── deploy/               Servicio de usuario antiguo (agente.service)
├── .github/workflows/    agente, asistente, escuela, ci, release, android, web
└── README.md, ROADMAP.md, LIMITACIONES.md, SIMULACIONES.md, CEREBRO.md, ESTADO.md
```

## 5. Las 3 siguientes tareas (de más a menos importante)

1. **Probar con un modelo real y corregir lo que salga.** Todo el valor del proyecto depende de esto y es lo único que nunca se ha ejecutado. Pasos: instalar Ollama y un modelo (o poner una clave de API gratuita como secreto `LLM_API_KEY` con las variables `LLM_BASE_URL` y `LLM_MODEL`), correr `python3 agente_ia/agent.py --verificar-modelo` y una tarea real, y pasarme los resultados. *Necesita al dueño; yo corrijo después.*
2. **Cerrar y publicar el modo servidor, y sacar la versión 0.3.0.** Hacer commit de lo pendiente, escribir `SERVIDOR.md`, añadir pruebas del `.service` y del instalador, unificar los dos servicios, y publicar `.deb` y APK nuevos para que lleven las correcciones de seguridad. *Lo hago yo; la publicación pide tu orden expresa.*
3. **Desbloquear lo que solo el dueño puede hacer:** activar GitHub Pages (arregla el flujo «Web»), crear la clave de firma permanente de Android y, con la web ya publicada, subir a Playwright al repositorio para que la interfaz tenga pruebas en CI.

## Lo que me falta saber (no bloquea este documento)
- Cuánta RAM tiene tu equipo y si ya probaste la app de Linux o la de Android (qué falló).
