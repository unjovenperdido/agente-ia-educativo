"""Modo sin modelo: el asistente SIN ningún modelo de lenguaje (ni API ni local).

Esto NO es razonar: son reglas fijas + herramientas + búsqueda en lo que tú guardaste. Sirve para que el programa haga
algo útil el primer día, sin instalar nada: calcular, decir la hora, recordar y recitar hechos, buscar en tus documentos y
memoria (SQLite FTS5/BM25) y, si hay Internet, buscar en la web o leer una URL. Cualquier otra cosa requiere un modelo.
"""
from __future__ import annotations

import ast
import math
import operator
import re

from asistente import guardar_hechos, t_buscar_documentos, t_buscar_memoria, t_buscar_web, t_leer_url
from config import Config
from db import DB
from razonamiento import escanear, tiempo_actual

_BIN = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
        ast.Mod: operator.mod, ast.Pow: operator.pow}
_FUN = {"sqrt": math.sqrt, "sin": math.sin, "cos": math.cos, "tan": math.tan, "log": math.log10, "ln": math.log,
        "abs": abs, "round": round, "floor": math.floor, "ceil": math.ceil}
_CONST = {"pi": math.pi, "e": math.e}


def calcular(expr: str) -> float:
    """Aritmética segura: recorre el árbol sintáctico y solo permite números, + - * / % ** y unas funciones."""
    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool):
            return n.value
        if isinstance(n, ast.BinOp) and type(n.op) in _BIN:
            a, b = ev(n.left), ev(n.right)
            if isinstance(n.op, ast.Pow) and (abs(b) > 1000 or abs(a) > 1e6):
                raise ValueError("potencia demasiado grande")
            return _BIN[type(n.op)](a, b)
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)):
            return -ev(n.operand) if isinstance(n.op, ast.USub) else ev(n.operand)
        if isinstance(n, ast.Name) and n.id in _CONST:
            return _CONST[n.id]
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in _FUN and len(n.args) == 1 and not n.keywords:
            return _FUN[n.func.id](ev(n.args[0]))
        raise ValueError("expresión no permitida")
    if len(expr) > 200:
        raise ValueError("expresión demasiado larga")
    r = ev(ast.parse(expr.replace("^", "**").replace(",", "."), mode="eval"))
    if isinstance(r, float) and not math.isfinite(r):
        raise ValueError("resultado no finito")
    return r


def _expresion(texto: str) -> str | None:
    """Saca una expresión aritmética del texto: «cuánto es 2+3*4», «calcula sqrt(16)+1», «(5+3)*2»."""
    m = re.search(r"((?:sqrt|sin|cos|tan|log|ln|abs|round|floor|ceil|pi|e)?[\s\d.,+\-*/%^()]*[\d)]"
                  r"(?:[\s.,+\-*/%^()]*(?:sqrt|sin|cos|tan|log|ln|abs|round|floor|ceil|pi|\d)[\s\d.,+\-*/%^()]*)*)", texto.lower())
    if not m:
        return None
    cand = m.group(1).strip()
    return cand if re.search(r"\d", cand) and re.search(r"[+\-*/%^]|sqrt|sin|cos|tan|log|ln|abs|round|floor|ceil", cand) else None


def _resp(texto: str, herramientas: list[str]) -> dict:
    return {"respuesta": texto, "pasos": 1, "herramientas": herramientas, "terminado": True, "modo": "sin_modelo", "detalle": []}


AYUDA = ("Estoy en **modo sin modelo**: solo sé calcular, decir la hora, recordar lo que me pidas («recuerda que…», «qué sabes de mí»), "
         "buscar en tus documentos y memoria, y buscar en la web («busca …», «lee https://…»). Para conversar y razonar de verdad "
         "necesito un modelo de lenguaje: instala Ollama (gratis, local) o configura una API. Mira «Cerebro local» en el README.")


def responder(cfg: Config, db: DB, texto: str) -> dict:
    t = texto.strip()
    bajo = t.lower()
    # 1. recordar / olvidar
    m = re.match(r"(?:recuerda|recuérdame|guarda|anota)(?: que)?[:\s]+(.{3,200})$", t, re.I)
    if m:
        hecho = m.group(1).strip()
        if escanear(hecho):
            return _resp("No guardo eso: parece una instrucción maliciosa.", [])
        guardar_hechos(db, [hecho])
        return _resp(f"Anotado: {hecho}", ["recordar"])
    if re.search(r"qué sabes de mí|que sabes de mi|qué recuerdas|que recuerdas|mis hechos", bajo):
        import json
        hs = json.loads(db.kv_get("hechos", "[]") or "[]")
        return _resp("Esto es lo que tengo anotado:\n" + "\n".join(f"- {h}" for h in hs[-30:]) if hs else "Aún no tengo nada anotado sobre ti.", ["memoria"])
    # 2. hora y fecha
    if re.search(r"\bqu[eé] hora\b|\bqu[eé] d[ií]a\b|\bfecha de hoy\b|\bqu[eé] fecha\b|\bhoy es\b", bajo):
        return _resp(tiempo_actual().split(". Úsala")[0].replace("Hora local del usuario: ", "Ahora: "), ["hora"])
    # 3. web (necesita Internet, no API)
    m = re.search(r"https?://\S+", t)
    if m and re.search(r"\b(lee|abre|resume|mira)\b", bajo):
        try:
            return _resp(t_leer_url(cfg, db, url=m.group(0).rstrip(".,)"))[:3000], ["leer_url"])
        except Exception as e:
            return _resp(f"No pude leer la página: {e}", ["leer_url"])
    m = re.match(r"(?:busca(?:r)?|b[uú]scame)(?: en (?:internet|la web))?[:\s]+(.{2,200})$", t, re.I)
    if m and "document" not in bajo and "memoria" not in bajo:
        return _resp(t_buscar_web(cfg, db, query=m.group(1)), ["buscar_web"])
    # 4. cálculo
    expr = _expresion(t)
    if expr:
        try:
            r = calcular(expr)
            return _resp(f"{expr.strip()} = {round(r, 10) if isinstance(r, float) else r}", ["calcular"])
        except (ValueError, SyntaxError, ZeroDivisionError, OverflowError, TypeError) as e:
            if re.search(r"calcul|cu[aá]nto es|resuelve", bajo):
                return _resp(f"No pude calcular «{expr.strip()}»: {e}", ["calcular"])
    # 5. lo que tú guardaste: documentos y memoria
    docs = t_buscar_documentos(cfg, db, consulta=t)
    mem = t_buscar_memoria(cfg, db, consulta=t)
    nada = lambda s: (not s) or s.lower().startswith(("sin ", "no hay", "no encontr", "(sin", "no hay coincidencias"))
    partes = []
    if not nada(docs):
        partes.append("De tus documentos:\n" + docs[:1500])
    if not nada(mem):
        partes.append("De mi memoria:\n" + mem[:1500])
    if partes:
        return _resp("\n\n".join(partes) + "\n\n(Son fragmentos encontrados por palabras clave; sin un modelo no puedo redactar una respuesta.)",
                     ["buscar_documentos", "buscar_memoria"])
    return _resp(AYUDA, [])
