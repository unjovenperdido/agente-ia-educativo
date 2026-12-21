# redis-developer/ArXivChatGuru

- Estrellas: 562 · Licencia: MIT · Puntuación: 57.84
- Calidad medida (docs, tipos, tests): 60.5/100

## Qué hace y cómo está hecho
Este repositorio tiene 14 archivos Python y 44 funciones. Patrones detectados: ninguno destacable.

## Patrones y técnicas
- (ninguno detectado)

## Errores comunes encontrados
- Ninguno detectado

## Herramientas de análisis estático
- **ruff**: 15 avisos (más frecuentes: I001 ×7, UP031 ×4, N999 ×1)
- **bandit**: 27 problemas (alta 1, media 0, baja 26); reglas: B101 ×26, B324 ×1
- **radon**: 1 bloques complejos (rango C o peor); la peor: _normalize_stat_values_for_table (app/qna/stats.py) con 11
- **vulture**: 1 elementos sin usar (import ×1)

## Experimentos (prueba y error)
- `import_smoke` → **ok** (0.03s)

## Qué aprendí
- **seguridad_codigo**: bandit encontró 1 problema(s) de severidad alta: 27 problemas (alta 1, media 0, baja 26); reglas: B101 ×26, B324 ×1
- **exito**: La estrategia 'import_smoke' pasó (fuerza 0.7).

## Recuerdos relacionados (de repos anteriores)
- (leccion · btel/svg_utils) [seguridad_codigo]: bandit encontró 1 problema(s) de severidad alta: 18 problemas (alta 1, media 0, baja 17); reglas: B101 ×17, B324 ×1
- (leccion · Aran404/SpotAPI) [seguridad_codigo]: bandit encontró 1 problema(s) de severidad alta: 1268 problemas (alta 1, media 2, baja 1265); reglas: B101 ×1234, B105 ×12, B106…
- (leccion · tconbeer/harlequin) [seguridad_codigo]: bandit encontró 4 problema(s) de severidad alta: 3811 problemas (alta 4, media 41, baja 3766); reglas: B101 ×3700, B603 ×21, B608…
