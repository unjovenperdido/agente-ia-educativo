"""Soluciones de referencia: SOLO para comprobar que cada ejercicio del currículo es resoluble y sus pruebas
correctas. El modelo nunca las ve."""
REF = {
"doble": "def doble(n):\n    return n * 2\n",
"es_par": "def es_par(n):\n    return n % 2 == 0\n",
"maximo": "def maximo(lista):\n    m = None\n    for x in lista:\n        if m is None or x > m:\n            m = x\n    return m\n",
"invertir": "def invertir(texto):\n    return texto[::-1]\n",
"contar_vocales": "def contar_vocales(texto):\n    return sum(1 for c in texto.lower() if c in 'aeiouáéíóú')\n",
"fizzbuzz": "def fizzbuzz(n):\n    r = []\n    for i in range(1, n + 1):\n        r.append('FizzBuzz' if i % 15 == 0 else 'Fizz' if i % 3 == 0 else 'Buzz' if i % 5 == 0 else str(i))\n    return r\n",
"es_palindromo": "def es_palindromo(texto):\n    import unicodedata\n    t = ''.join(c for c in unicodedata.normalize('NFD', texto.lower()) if c.isalnum())\n    return t == t[::-1]\n",
"frecuencias": "def frecuencias(texto):\n    d = {}\n    for w in texto.lower().split():\n        d[w] = d.get(w, 0) + 1\n    return d\n",
"fibonacci": "def fibonacci(n):\n    r, a, b = [], 0, 1\n    for _ in range(n):\n        r.append(a)\n        a, b = b, a + b\n    return r\n",
"primos_hasta": "def primos_hasta(n):\n    if n < 2:\n        return []\n    c = [True] * (n + 1)\n    c[0] = c[1] = False\n    for i in range(2, int(n ** 0.5) + 1):\n        if c[i]:\n            for j in range(i * i, n + 1, i):\n                c[j] = False\n    return [i for i, p in enumerate(c) if p]\n",
"aplanar": "def aplanar(lista):\n    r = []\n    for x in lista:\n        if isinstance(x, list):\n            r.extend(aplanar(x))\n        else:\n            r.append(x)\n    return r\n",
"anagramas": "def son_anagramas(a, b):\n    f = lambda s: sorted(s.lower().replace(' ', ''))\n    return f(a) == f(b)\n",
"romano": "def romano_a_entero(s):\n    v = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}\n    t = 0\n    for i, c in enumerate(s):\n        if i + 1 < len(s) and v[c] < v[s[i + 1]]:\n            t -= v[c]\n        else:\n            t += v[c]\n    return t\n",
"balanceado": "def balanceado(texto):\n    par = {')': '(', ']': '[', '}': '{'}\n    p = []\n    for c in texto:\n        if c in '([{':\n            p.append(c)\n        elif c in par:\n            if not p or p.pop() != par[c]:\n                return False\n    return not p\n",
"merge": "def mezclar(a, b):\n    i = j = 0\n    r = []\n    while i < len(a) and j < len(b):\n        if a[i] <= b[j]:\n            r.append(a[i]); i += 1\n        else:\n            r.append(b[j]); j += 1\n    return r + a[i:] + b[j:]\n",
"lru": "from collections import OrderedDict\n\n\nclass CacheLRU:\n    def __init__(self, capacidad):\n        self.c = capacidad\n        self.d = OrderedDict()\n\n    def get(self, k):\n        if k not in self.d:\n            return None\n        self.d.move_to_end(k)\n        return self.d[k]\n\n    def put(self, k, v):\n        self.d[k] = v\n        self.d.move_to_end(k)\n        if len(self.d) > self.c:\n            self.d.popitem(last=False)\n",
}
