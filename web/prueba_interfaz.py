#!/usr/bin/env python3
"""Prueba de la interfaz web con Chrome sin pantalla: `python3 web/prueba_interfaz.py` (necesita `pip install playwright` y Chrome).

No usa Internet: las direcciones externas (motor WebLLM, Hugging Face, proveedor de nube) se interceptan.
Comprueba pestañas, utilidad JSON, aviso de WebGPU, aviso de tamaño antes de descargar, que NO se contacte con
jsDelivr ni Hugging Face sin aceptar, el camino del chat local con un motor falso, y que el chat en la nube sigue funcionando.
"""
import json
import pathlib
import sys

from playwright.sync_api import sync_playwright

PAGINA = (pathlib.Path(__file__).parent / "index.html").resolve().as_uri()
GPU_FALSA = "Object.defineProperty(navigator, 'gpu', {configurable: true, value: {requestAdapter: async () => ({features: new Set(['shader-f16'])})}});"
MOTOR_FALSO = """
export async function CreateMLCEngine(id, o) {
  o.initProgressCallback({progress: 0.5, text: 'descargando'}); o.initProgressCallback({progress: 1, text: 'listo'});
  return {chat: {completions: {create: async a => ({choices: [{message: {content: 'Respuesta local a: ' + a.messages[a.messages.length - 1].content}}]})}}};
}
"""
fallos = []


def esperar(pag, cond, segundos=15):
    """Sondea desde Python: la CSP de la página prohíbe eval, y wait_for_function lo usa."""
    for _ in range(int(segundos * 10)):
        if cond():
            return True
        pag.wait_for_timeout(100)
    raise AssertionError("tiempo agotado esperando una condición")


def comprobar(cond, texto):
    print(("  ok  " if cond else "  FALLA ") + texto)
    if not cond:
        fallos.append(texto)


def nueva_pagina(b, gpu=False, motor="falso", nube=False):
    ctx = b.new_context()
    pag = ctx.new_page()
    pag.errores, pag.externas = [], []
    pag.on("pageerror", lambda e: pag.errores.append(str(e)))
    pag.on("console", lambda m: m.type == "error" and pag.errores.append(m.text))
    if gpu:
        pag.add_init_script(GPU_FALSA)
    if nube:
        pag.add_init_script("localStorage.setItem('cfg', JSON.stringify({url:'https://api.ejemplo.test/v1', modelo:'m', capaz:'', clave:'CLAVE-SECRETA', hechos:false}));")

    def ruta(r):
        u = r.request.url
        pag.externas.append(u)
        if "cdn.jsdelivr.net" in u and motor == "falso":
            return r.fulfill(status=200, content_type="text/javascript", body=MOTOR_FALSO)
        if "api.ejemplo.test" in u:
            cuerpo = json.loads(r.request.post_data)
            pag.cuerpo_nube = cuerpo
            return r.fulfill(status=200, content_type="application/json", headers={"access-control-allow-origin": "*"},
                             body=json.dumps({"choices": [{"message": {"content": json.dumps({"respuesta": "Hola desde la nube"})}}]}))
        return r.abort()
    pag.route("https://**/*", ruta)
    pag.goto(PAGINA)
    return pag


def main():
    with sync_playwright() as p:
        try:
            b = p.chromium.launch(channel="chrome", args=["--no-sandbox"])
        except Exception:
            b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])

        print("Pestañas y utilidad JSON")
        pag = nueva_pagina(b)
        comprobar(pag.is_visible("#vChat") and not pag.is_visible("#vUtil"), "arranca en el chat")
        pag.click("#tUtil")
        comprobar(pag.is_visible("#vUtil") and not pag.is_visible("#vChat"), "la pestaña Utilidades se ve y el chat se oculta")
        pag.fill("#jIn", '{"a":[1,2],"b":{"c":null}}')
        pag.click("#jFmt")
        comprobar(pag.input_value("#jOut") == '{\n  "a": [\n    1,\n    2\n  ],\n  "b": {\n    "c": null\n  }\n}', "da formato")
        pag.click("#jMin")
        comprobar(pag.input_value("#jOut") == '{"a":[1,2],"b":{"c":null}}', "minifica")
        pag.fill("#jIn", '{\n  "a": 1,\n  "b": \n}')
        pag.click("#jFmt")
        msg = pag.inner_text("#jMsg")
        comprobar("línea 4" in msg and pag.input_value("#jOut") == "", "JSON inválido: dice la línea y no deja resultado (" + msg + ")")
        comprobar(pag.externas == [], "las utilidades no hacen ninguna petición de red")
        pag.fill("#jIn", '<img src=x onerror="window.__xss=1">')
        pag.click("#jFmt")
        comprobar(pag.evaluate("window.__xss") is None, "el texto pegado no se interpreta como HTML")
        comprobar(not pag.errores, "sin errores de consola: " + str(pag.errores))

        print("Sin WebGPU (Chrome sin pantalla no trae tarjeta gráfica)")
        pag = nueva_pagina(b)
        pag.select_option("#mSel", "navegador")
        esperar(pag, lambda: pag.input_value("#mSel") == "nube")
        texto = pag.inner_text("#chat")
        comprobar("WebGPU" in texto or "tarjeta gráfica" in texto, "avisa de que no hay WebGPU")
        comprobar("Las utilidades siguen funcionando" in texto, "dice que las utilidades siguen disponibles")
        comprobar(not pag.evaluate("document.getElementById('dAviso').open"), "no ofrece descargar nada")
        pag.click("#tUtil"); pag.fill("#jIn", "[1]"); pag.click("#jFmt")
        comprobar(pag.input_value("#jOut") == "[\n  1\n]", "las utilidades siguen funcionando")
        comprobar(pag.externas == [], "sin WebGPU no se contacta con nadie")

        print("Aviso de tamaño antes de descargar")
        pag = nueva_pagina(b, gpu=True)
        pag.select_option("#mSel", "navegador")
        pag.wait_for_selector("#dAviso[open]")
        aviso = pag.inner_text("#aTexto")
        comprobar("≈ 290 MB" in aviso and "huggingface.co" in aviso and "jsdelivr" in aviso, "el aviso dice tamaño y servidores")
        comprobar(pag.externas == [], "con el aviso abierto todavía no se ha pedido nada")
        pag.click("#aNo")
        pag.wait_for_timeout(300)
        comprobar(pag.input_value("#mSel") == "nube" and pag.externas == [], "al cancelar vuelve a la nube y no se descarga nada")

        print("Aceptar la descarga con un motor falso")
        pag = nueva_pagina(b, gpu=True)
        pag.select_option("#mSel", "navegador")
        pag.wait_for_selector("#dAviso[open]")
        pag.click("#aSi")
        esperar(pag, lambda: pag.inner_text("#mEstado").startswith("listo"))
        comprobar(any("cdn.jsdelivr.net/npm/@mlc-ai/web-llm@" in u for u in pag.externas), "tras aceptar se pide el motor de versión fija")
        pag.fill("#q", "¿Qué tal?"); pag.press("#q", "Enter")
        pag.wait_for_selector(".msg.a")
        comprobar("Respuesta local a: ¿Qué tal?" in pag.inner_text(".msg.a"), "el chat responde con el motor local")
        comprobar(not any("api.ejemplo.test" in u for u in pag.externas), "el chat local no llama a la nube")
        comprobar(pag.evaluate("localStorage.getItem('modeloListo')") == '"Qwen2.5-0.5B-Instruct-q4f16_1-MLC"', "recuerda que el modelo ya se descargó")
        comprobar(not pag.errores, "sin errores de consola: " + str(pag.errores))

        print("Si falla la descarga")
        pag = nueva_pagina(b, gpu=True, motor="caido")
        pag.select_option("#mSel", "navegador")
        pag.wait_for_selector("#dAviso[open]")
        pag.click("#aSi")
        esperar(pag, lambda: "No se pudo cargar" in pag.inner_text("#chat"))
        comprobar(pag.input_value("#mSel") == "nube", "vuelve a la nube y lo dice")

        print("El chat en la nube sigue funcionando")
        pag = nueva_pagina(b, nube=True)
        pag.fill("#q", "hola"); pag.press("#q", "Enter")
        pag.wait_for_selector(".msg.a")
        comprobar("Hola desde la nube" in pag.inner_text(".msg.a"), "responde con el proveedor configurado")
        comprobar(True if not hasattr(pag, "cuerpo_nube") else "CLAVE-SECRETA" not in json.dumps(pag.cuerpo_nube), "la clave no viaja en el cuerpo de la petición")
        comprobar(not pag.errores, "sin errores de consola: " + str(pag.errores))
        b.close()
    if fallos:
        print("\nFALLARON %d comprobaciones" % len(fallos))
        sys.exit(1)
    print("\nOK: interfaz web")


if __name__ == "__main__":
    main()
