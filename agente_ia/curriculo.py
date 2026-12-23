"""Plan de estudios de programación: ejercicios por niveles con pruebas ocultas para el modelo.
Cada ejercicio: id, nivel, titulo, enunciado (lo que ve el modelo) y tests (unittest; el modelo NO los ve,
solo ve los mensajes de error, como en una corrección real). La solución debe definir `firma` en solucion.py."""
from __future__ import annotations

HEAD = "import unittest\nfrom solucion import *\n\n\nclass T(unittest.TestCase):\n"


def _t(body: str) -> str:
    return HEAD + "".join("    " + l + "\n" if l else "\n" for l in body.strip("\n").split("\n")) + \
        "\n\nif __name__ == '__main__':\n    unittest.main()\n"


EJERCICIOS = [
    # ---- Nivel 1: lo básico ----
    dict(id="doble", nivel=1, titulo="Doble", firma="doble",
         enunciado="Escribe `doble(n)` que devuelva el doble del número n.",
         tests=_t("def test_a(self):\n    self.assertEqual(doble(4), 8)\n    self.assertEqual(doble(-3), -6)\n    self.assertEqual(doble(0), 0)\n    self.assertEqual(doble(1.5), 3.0)")),
    dict(id="es_par", nivel=1, titulo="Par o impar", firma="es_par",
         enunciado="Escribe `es_par(n)` que devuelva True si el entero n es par y False si no (incluye negativos y 0).",
         tests=_t("def test_a(self):\n    self.assertIs(es_par(2), True)\n    self.assertIs(es_par(7), False)\n    self.assertIs(es_par(0), True)\n    self.assertIs(es_par(-4), True)\n    self.assertIs(es_par(-3), False)")),
    dict(id="maximo", nivel=1, titulo="Máximo sin max()", firma="maximo",
         enunciado="Escribe `maximo(lista)` que devuelva el mayor elemento de una lista de números, recorriéndola con un bucle (sin usar max()). Si la lista está vacía devuelve None.",
         tests=_t("def test_a(self):\n    self.assertEqual(maximo([3, 9, 2]), 9)\n    self.assertEqual(maximo([-5, -2, -9]), -2)\n    self.assertEqual(maximo([7]), 7)\n    self.assertIsNone(maximo([]))")),
    dict(id="invertir", nivel=1, titulo="Invertir texto", firma="invertir",
         enunciado="Escribe `invertir(texto)` que devuelva el texto al revés.",
         tests=_t("def test_a(self):\n    self.assertEqual(invertir('hola'), 'aloh')\n    self.assertEqual(invertir(''), '')\n    self.assertEqual(invertir('a b'), 'b a')")),
    # ---- Nivel 2: cadenas, listas y diccionarios ----
    dict(id="contar_vocales", nivel=2, titulo="Contar vocales", firma="contar_vocales",
         enunciado="Escribe `contar_vocales(texto)` que cuente las vocales (a, e, i, o, u, mayúsculas o minúsculas; también cuentan á é í ó ú).",
         tests=_t("def test_a(self):\n    self.assertEqual(contar_vocales('Hola Mundo'), 4)\n    self.assertEqual(contar_vocales('xyz'), 0)\n    self.assertEqual(contar_vocales('AEIOU'), 5)\n    self.assertEqual(contar_vocales('canción'), 3)")),
    dict(id="fizzbuzz", nivel=2, titulo="FizzBuzz", firma="fizzbuzz",
         enunciado="Escribe `fizzbuzz(n)` que devuelva una lista de cadenas del 1 al n: 'Fizz' si es múltiplo de 3, 'Buzz' si es de 5, 'FizzBuzz' si es de ambos, y si no el número como cadena.",
         tests=_t("def test_a(self):\n    self.assertEqual(fizzbuzz(5), ['1', '2', 'Fizz', '4', 'Buzz'])\n    self.assertEqual(fizzbuzz(15)[-1], 'FizzBuzz')\n    self.assertEqual(fizzbuzz(0), [])")),
    dict(id="es_palindromo", nivel=2, titulo="Palíndromo", firma="es_palindromo",
         enunciado="Escribe `es_palindromo(texto)`: True si el texto se lee igual al derecho y al revés, ignorando mayúsculas, espacios y signos de puntuación (solo cuentan letras y dígitos).",
         tests=_t("def test_a(self):\n    self.assertIs(es_palindromo('Anita lava la tina'), True)\n    self.assertIs(es_palindromo('Hola'), False)\n    self.assertIs(es_palindromo('¿Acaso hubo búhos acá?'), True)\n    self.assertIs(es_palindromo(''), True)")),
    dict(id="frecuencias", nivel=2, titulo="Frecuencia de palabras", firma="frecuencias",
         enunciado="Escribe `frecuencias(texto)` que devuelva un diccionario {palabra: veces} con las palabras en minúsculas, separadas por espacios en blanco.",
         tests=_t("def test_a(self):\n    self.assertEqual(frecuencias('a b a'), {'a': 2, 'b': 1})\n    self.assertEqual(frecuencias('Hola hola  HOLA'), {'hola': 3})\n    self.assertEqual(frecuencias(''), {})")),
    # ---- Nivel 3: algoritmos ----
    dict(id="fibonacci", nivel=3, titulo="Fibonacci", firma="fibonacci",
         enunciado="Escribe `fibonacci(n)` que devuelva la lista con los primeros n números de Fibonacci (empezando en 0, 1). n=0 devuelve [].",
         tests=_t("def test_a(self):\n    self.assertEqual(fibonacci(0), [])\n    self.assertEqual(fibonacci(1), [0])\n    self.assertEqual(fibonacci(7), [0, 1, 1, 2, 3, 5, 8])\n    self.assertEqual(fibonacci(50)[-1], 7778742049)")),
    dict(id="primos_hasta", nivel=3, titulo="Primos", firma="primos_hasta",
         enunciado="Escribe `primos_hasta(n)` que devuelva la lista ordenada de números primos menores o iguales que n. Debe ser rápida para n=100000.",
         tests=_t("def test_a(self):\n    self.assertEqual(primos_hasta(1), [])\n    self.assertEqual(primos_hasta(2), [2])\n    self.assertEqual(primos_hasta(20), [2, 3, 5, 7, 11, 13, 17, 19])\n    self.assertEqual(len(primos_hasta(100000)), 9592)")),
    dict(id="aplanar", nivel=3, titulo="Aplanar listas", firma="aplanar",
         enunciado="Escribe `aplanar(lista)` que convierta una lista con listas anidadas a cualquier profundidad en una lista plana, conservando el orden. Las cadenas NO se separan en letras.",
         tests=_t("def test_a(self):\n    self.assertEqual(aplanar([1, [2, [3, [4]], 5]]), [1, 2, 3, 4, 5])\n    self.assertEqual(aplanar([]), [])\n    self.assertEqual(aplanar(['ab', ['cd']]), ['ab', 'cd'])\n    self.assertEqual(aplanar([[], [[]]]), [])")),
    dict(id="anagramas", nivel=3, titulo="Anagramas", firma="son_anagramas",
         enunciado="Escribe `son_anagramas(a, b)`: True si las dos palabras tienen exactamente las mismas letras (ignorando mayúsculas y espacios), en otro orden o igual.",
         tests=_t("def test_a(self):\n    self.assertIs(son_anagramas('Roma', 'amor'), True)\n    self.assertIs(son_anagramas('hola', 'halo '), True)\n    self.assertIs(son_anagramas('casa', 'cass'), False)\n    self.assertIs(son_anagramas('a', 'aa'), False)")),
    # ---- Nivel 4: estructuras y diseño ----
    dict(id="romano", nivel=4, titulo="Romano a entero", firma="romano_a_entero",
         enunciado="Escribe `romano_a_entero(s)` que convierta un número romano válido (I,V,X,L,C,D,M; con restas como IV o CM) a entero.",
         tests=_t("def test_a(self):\n    self.assertEqual(romano_a_entero('III'), 3)\n    self.assertEqual(romano_a_entero('IV'), 4)\n    self.assertEqual(romano_a_entero('IX'), 9)\n    self.assertEqual(romano_a_entero('LVIII'), 58)\n    self.assertEqual(romano_a_entero('MCMXCIV'), 1994)")),
    dict(id="balanceado", nivel=4, titulo="Paréntesis balanceados", firma="balanceado",
         enunciado="Escribe `balanceado(texto)`: True si todos los paréntesis (), corchetes [] y llaves {} del texto están bien cerrados y anidados; otros caracteres se ignoran.",
         tests=_t("def test_a(self):\n    self.assertIs(balanceado('([]{})'), True)\n    self.assertIs(balanceado('(]'), False)\n    self.assertIs(balanceado('((('), False)\n    self.assertIs(balanceado(')('), False)\n    self.assertIs(balanceado('a(b)c'), True)\n    self.assertIs(balanceado(''), True)")),
    dict(id="merge", nivel=4, titulo="Mezclar listas ordenadas", firma="mezclar",
         enunciado="Escribe `mezclar(a, b)` que reciba dos listas ya ordenadas de menor a mayor y devuelva una sola lista ordenada con todos los elementos, sin ordenar de nuevo todo con sorted() ni .sort() (recórrelas con dos índices).",
         tests=_t("def test_a(self):\n    self.assertEqual(mezclar([1, 3, 5], [2, 4]), [1, 2, 3, 4, 5])\n    self.assertEqual(mezclar([], [1]), [1])\n    self.assertEqual(mezclar([1, 1], [1]), [1, 1, 1])\n    a, b = [1, 2], [3]\n    mezclar(a, b)\n    self.assertEqual((a, b), ([1, 2], [3]))")),
    dict(id="lru", nivel=4, titulo="Caché LRU", firma="CacheLRU",
         enunciado="Escribe la clase `CacheLRU(capacidad)` con `get(clave)` (devuelve el valor o None; marca la clave como usada recientemente) y `put(clave, valor)` (si se supera la capacidad, elimina la clave menos usada recientemente).",
         tests=_t("def test_a(self):\n    c = CacheLRU(2)\n    c.put('a', 1); c.put('b', 2)\n    self.assertEqual(c.get('a'), 1)\n    c.put('c', 3)\n    self.assertIsNone(c.get('b'))\n    self.assertEqual(c.get('a'), 1)\n    self.assertEqual(c.get('c'), 3)\n    c.put('a', 10)\n    self.assertEqual(c.get('a'), 10)\n    c.put('d', 4)\n    self.assertIsNone(c.get('c'))")),
]

POR_ID = {e["id"]: e for e in EJERCICIOS}
