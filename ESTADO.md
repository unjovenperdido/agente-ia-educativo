# ESTADO del proyecto

Revisado el 31-dic-2026 sobre `main` (`55007c8`, PR #8 unido). Lo marcado «comprobado» se ejecutó en esta revisión; lo demás se dice explícitamente. Este documento es público: no recoge detalles de problemas abiertos.

## 1. Qué hace y cuál es la meta

**Meta:** una IA gratuita, educativa y autónoma que aprende programación estudiando repositorios públicos de GitHub y que puede usarse como asistente («una IA como Claude, pero gratis y con límites»): en la nube de GitHub, en Linux, en Android y en el navegador, y a futuro en un servidor propio.

**Qué hace hoy** (núcleo en Python, solo biblioteca estándar, ~5.300 líneas en 34 módulos):
- **Aprende solo:** elige temas, busca repos con la API REST de GitHub, los puntúa, los analiza, ejecuta sus pruebas en un entorno aislado con límites, registra fallos y lecciones, y escribe una nota por repositorio. El estado vive en SQLite y en la rama `estado`.
- **Notas de estudio:** cada nota responde qué problema resuelve el repo, cómo se usa (un ejemplo del README), cómo está organizado y qué se puede aprender. Se redactan con el README y el código, que se tratan como datos y nunca como instrucciones. Lo que no consta se dice; lo que el modelo no leyó debe ir marcado «(deducido)».
- **Preguntar a las notas** (`--ask`, o el campo `pregunta` del flujo «Agente educativo»): responde solo con las notas, cita `[dueño/repo]`, dice «No lo he aprendido todavía» si no lo sabe y no ejecuta código.
- **Asistente (ReAct)** con herramientas, guardas anti-bucle y escáner de inyección; **enrutador** de dos niveles; **escuela** de 15 ejercicios; **modo sin modelo**; **mantenimiento** («sueño») que olvida lo propio sin uso.
- **Presentaciones:** app local de Linux (`.deb`/`.pyz`), app Android, versión web de un solo archivo.
- **Modelo en la nube gratuito** por API compatible con OpenAI (configurado hoy: Groq, `openai/gpt-oss-20b`; clave solo como secreto de Actions).

## 2. Qué funciona (con evidencia)

| Componente | Evidencia |
|---|---|
| Núcleo Python | `python3 tests/test_agente.py` → **193 pruebas OK** (1 omitida: una prueba de procesos que no corre como root). También OK con un HOME limpio. |
| Integración continua | «Pruebas» en verde en `main` (`55007c8`) y en los PR #6, #7 y #8 (los que comprobé uno a uno hoy). |
| Aislamiento del código ajeno | Landlock (y seccomp) con autoprueba real en cada equipo; sin aislamiento verificado **no se ejecuta nada**; sin red por defecto. Autoprueba verificada en el entorno de Actions (Landlock ABI 8) y en pruebas locales, incluida la simulación de un equipo sin aislamiento en todas las rutas (agente, escuela, panel, asistente). |
| Estado en la nube | «Agente educativo» publica el estado en la rama `estado` tras un validador que rechaza rutas peligrosas, enlaces y tamaños excesivos. Última ejecución: verde, validador OK. |
| Modelo real | `--ping-modelo` responde con Groq (`openai/gpt-oss-20b`) desde Actions; ejecuciones de 2 ciclos con 2 respuestas del modelo y 0 fallos. Modelos de razonamiento: se reintenta con más tokens si gastan todo pensando. |
| Notas nuevas | Probadas con el modelo real: cuatro secciones, ejemplo copiado del README, «El README no incluye un ejemplo» cuando no lo hay. Si el modelo no respeta el formato se usa una plantilla y la nota lo dice. |
| Preguntar a las notas | Probado en Actions con 3 preguntas: dos respondidas con cita del repositorio y una fuera de las notas → «No lo he aprendido todavía.» También por línea de comandos con el estado real. |
| Resistencia a fallos | `python3 tests/simulador.py` → 9 de 9 escenarios (servidor de modelo falso). |
| Lógica de la versión web | `node web/prueba_nucleo.js` → OK. |
| Releases existentes | `v0.1.0`, `v0.2.0`, `android-v0.1.0`, `android-v0.2.0` (anteriores a casi todo lo de arriba). No se ha publicado nada nuevo. |

## 3. Qué falta

- **Las notas antiguas (≈490) siguen en el formato anterior** y «preguntar» las ignora: solo cuentan las notas con las cuatro secciones. Falta una forma de renovarlas.
- **El descubrimiento de repos está saturado en los temas actuales:** en 7 ciclos seguidos de esta revisión la búsqueda devolvió «+0 repos nuevos», así que no se estudió ninguno y no hubo nota nueva. Falta ampliar o renovar los temas.
- **«(deducido)» solo está comprobado en pruebas y en su parte mecánica** (el ejemplo de uso se contrasta con el README). Que el modelo real lo ponga donde toca en una nota nueva **aún no se ha visto** (ver §4).
- Flujo «Web»: requiere activar GitHub Pages (solo el dueño del repositorio).
- Modo servidor: faltan `SERVIDOR.md`, pruebas del `.service` y del instalador, y unificar `deploy/agente.service` con `packaging/agente-ia.service`.
- Clave de firma permanente de Android (la crea el dueño con `android/crear_clave_firma.sh`).
- Android sin enrutador, revisor ni documentos; la web no lee páginas externas (CORS).
- Pendientes menores de robustez y de tipos (mypy): se tratan en el chat, no aquí.
- La consolidación de memoria por resúmenes con modelo no existe: hoy solo se olvida, se quitan duplicados y se aplica un tope.

## 4. Qué nunca se probó

- **«(deducido)» con el modelo real en una nota nueva** (ver §3).
- **Ninguna ruta con un modelo local** (Ollama, llama.cpp). Todo lo real fue con un proveedor en la nube.
- **Tu equipo (Linux Mint, 4 GB):** nunca se ejecutó `--doctor` allí, así que no se sabe si su kernel ofrece Landlock; la `.deb` nunca se instaló en un Linux real (exige Python ≥ 3.11; Mint 21 trae 3.10).
- **bubblewrap** como nivel de aislamiento: no hay `bwrap` en los entornos de prueba (Landlock sí está probado).
- **Android 0.2.0** en un teléfono, y el APK tal como queda tras los cambios de seguridad.
- **El servicio systemd en un sistema real** y el bucle continuo de mantenimiento durante muchas horas.
- **La interfaz web** de forma automática desde el 24-dic (su script no está en el repositorio).
- **Límites de cupo reales** del proveedor gratuito en una ejecución larga (20 ciclos o más).

## 5. Estructura de carpetas

```
agente-ia-educativo/
├── agente_ia/            Núcleo Python (34 módulos)
│   ├── agent.py            CLI y bucle continuo
│   ├── aislamiento.py, sandbox.py   Aislamiento verificado y ejecución con límites
│   ├── contexto.py         README/estructura/API de un repo y mensajes seguros para el modelo
│   ├── journal.py          Notas de estudio y diario de ciclos
│   ├── preguntar.py        Preguntas a las notas (solo notas, con cita, sin ejecutar código)
│   ├── llm.py, enrutador.py   Cliente de modelos, reintentos, enrutador y revisor
│   ├── memory.py, db.py, mantenimiento.py   Memoria SQLite+FTS5 y olvido
│   ├── asistente.py, razonamiento.py, basico.py   Asistente, guardas y modo sin modelo
│   ├── github_client.py, scoring.py, topics.py, planner.py   Selección de repos y temas
│   ├── analyzer.py, plugins.py, deps.py   Análisis estático y dependencias
│   ├── curriculo.py, escuela.py, fixer.py, skills.py   Enseñanza y arreglos
│   └── app.py, multimodal.py, documentos.py, conversaciones.py, digest.py, dashboard.py, bench.py, capabilities.py
├── tests/                test_agente.py (193), test_android.py, simulador.py, referencias.py
├── web/                  Versión web (plantilla + núcleo → index.html)
├── android/              App Java, Gradle, script de clave de firma
├── packaging/            build.py (.deb/.pyz), servicio e instalador de servidor, validar_estado.py
├── deploy/               Servicio de usuario antiguo
├── .github/workflows/    agente, ci, release, android, web, asistente, escuela
└── README.md, ROADMAP.md, LIMITACIONES.md, SIMULACIONES.md, CEREBRO.md, ESTADO.md
```

## 6. Siguientes tareas

1. **Renovar las notas antiguas y ampliar los temas**, para que «preguntar» tenga de dónde responder y se vea el «(deducido)» con el modelo real.
2. **Comprobar el equipo del dueño:** `python3 agente_ia/agent.py --doctor` en su Mint.
3. **Cerrar el modo servidor y preparar la 0.3.0** (ver la propuesta en el chat; publicar solo con orden expresa).
