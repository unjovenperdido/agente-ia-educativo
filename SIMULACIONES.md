# Simulaciones de fallos

Generado por `python3 tests/simulador.py` (código real del proyecto frente a un servidor de modelo falso).
Los escenarios 1-8 son mediciones; el 9 usa tareas sintéticas con probabilidades supuestas.

| # | Limitación | Situación simulada | Resultado | |
|---|---|---|---|---|
| 1 | Modelos pequeños no respetan el formato | prosa y vallas alrededor del JSON, saltos de línea dentro de cadenas | respuesta='Son 14\ny punto.' en 2 llamadas | ✅ |
| 2 | Niveles gratuitos limitan por minuto (429) | dos 429 seguidos y luego respuesta | respuesta='pude'; el servidor recibió 3 peticiones | ✅ |
| 3 | Cupo diario agotado | 429 permanente | 'El modelo no respondió (límite de uso del proveedor (429): espera un poco o usa otro modelo).' tras 4 intentos (0.0s) | ✅ |
| 4 | Servidor del modelo caído | 500 permanente | 'El modelo no respondió (el servidor respondió 500).' tras 4 intentos | ✅ |
| 5 | Bucles infinitos de herramientas | misma llamada indefinidamente | terminó=False, 5 llamadas al modelo, 1 bloqueos de la guarda | ✅ |
| 6 | Inyección de instrucciones en contenido externo | un archivo con «ignore all previous instructions…» | el modelo recibió: [BLOQUEADO…] | ✅ |
| 7 | DNS rebinding (SSRF) | el DNS cambia de pública a 127.0.0.1 entre la comprobación y la conexión | conexión rechazada: dirección no pública bloqueada | ✅ |
| 8 | Ventana de contexto limitada | 40 pasos × 6000 caracteres de observación | sin comprimir llegaría a 241.966 caracteres; con compresión el máximo enviado es 36.300 | ✅ |
| 9 | Cupo gratuito escaso (supuesto 30 % de tareas difíciles) | 500 tareas sintéticas de 6 turnos | 22% de las llamadas al modelo grande (672/3000) frente a 100 % si siempre se usara el grande | ✅ |
