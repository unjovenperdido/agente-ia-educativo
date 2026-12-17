# Agente IA educativo

Un bucle autónomo, gratuito y experimental que busca repositorios públicos de GitHub, los estudia,
los prueba en un sandbox y documenta lo aprendido. Se ejecuta solo en GitHub Actions (gratis en
repositorios públicos) o en tu propio equipo.

## Cómo funciona en la nube

- Una vez al día, el workflow **Agente educativo** corre 20 ciclos (editable en el workflow) y guarda su estado en la rama **`estado`**
  (base de datos SQLite, notas en `conocimiento/`, diario por ciclo y `STATUS.md` con el panel).
- Dos jobs separados: `estudiar` (ejecuta código ajeno, **solo permisos de lectura**) y `guardar`
  (publica el estado, **no ejecuta código ajeno**). Así un repo malicioso no puede escribir en tu repositorio.
- Cada ejecución arranca en una máquina virtual nueva y se destruye al terminar.

## Puesta en marcha (5 minutos)

1. Crea un repositorio **público** en GitHub (por ejemplo `agente-ia-educativo`) y sube este contenido.
2. Pestaña **Settings → Actions → General → Workflow permissions**: elige *Read and write permissions*.
3. Pestaña **Actions → Agente educativo → Run workflow** para lanzar la primera ejecución.
4. Mira la rama `estado`: `STATUS.md` muestra el progreso y `conocimiento/` las notas didácticas.

## Uso local

```bash
python3 agente_ia/agent.py --simulate --cycles 8 --sleep 0      # sin red, seguro
python3 -m unittest discover -s tests -v                        # pruebas del agente
python3 agente_ia/agent.py --real                               # solo análisis estático
```

`--execute-untrusted` ejecuta pruebas de repos ajenos: úsalo solo en la nube o dentro de una VM.
Para un servicio local con reinicio automático, mira `deploy/agente.service`.

## Límites conocidos

- Sin LLM, el aprendizaje es estadístico simple. Con `OLLAMA_MODEL` (local) mejoran las explicaciones.
- Imágenes con Pillow son tarjetas, no generativas. El video usa ffmpeg (el workflow lo instala); no lo pude probar de extremo a extremo.
- El estado crece con el tiempo: si la rama `estado` pesa demasiado, se puede reiniciar (el diario se conserva en Markdown).
