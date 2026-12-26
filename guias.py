# guias.py — Guías teóricas por OA (1° Medio)
GUIAS = {
    "OA3": {
        "titulo": "Productos notables y factorización",
        "explicacion": """
### ¿Qué son los productos notables?
Son expresiones que aparecen tan seguido que conviene memorizarlas para no multiplicar término a término cada vez.

- **Cuadrado de binomio:** (a + b)² = a² + 2ab + b²
- **Cuadrado con resta:** (a - b)² = a² - 2ab + b²
- **Suma por diferencia:** (a + b)(a - b) = a² - b²

### Factorización
Es el proceso inverso: convertir una suma en producto.

- **Factor común:** extraer el número y la letra que se repiten en todos los términos.
  Ejemplo: 10x² + 5x = 5x(2x + 1)
- **Diferencia de cuadrados:** a² - b² = (a + b)(a - b)
- **Trinomio cuadrado perfecto:** a² + 2ab + b² = (a + b)²
- **Trinomio x² + bx + c:** buscar dos números que sumen b y multipliquen c.
  Ejemplo: x² + 7x + 12 = (x + 3)(x + 4) porque 3+4=7 y 3·4=12

### Tip para no equivocarse
Cuando factorices, verifica siempre multiplicando de vuelta: si expandes el resultado, debes obtener la expresión original.
""",
    },
    "OA4": {
        "titulo": "Ecuaciones y sistemas lineales",
        "explicacion": """
### Ecuación lineal con una incógnita
Una ecuación es una balanza: lo que haces a un lado debes hacerlo al otro.

Pasos:
1. Distribuir si hay paréntesis.
2. Agrupar términos semejantes.
3. Despejar la incógnita.

Ejemplo: 2(x - 3) + 4 = 12
- 2x - 6 + 4 = 12
- 2x - 2 = 12
- 2x = 14
- x = 7

### Sistemas de ecuaciones 2×2
Dos ecuaciones, dos incógnitas. Métodos:
- **Sustitución:** despejar una variable y reemplazarla en la otra ecuación.
- **Reducción:** sumar o restar las ecuaciones para eliminar una variable.
- **Igualación:** despejar la misma variable en ambas e igualar.

Ejemplo con reducción:
x + y = 36
x - y = 12
Sumando: 2x = 48 → x = 24 → y = 12.
""",
    },
    "OA5": {
        "titulo": "Funciones lineales y afines",
        "explicacion": """
### Función lineal y función afín
- **Función lineal:** f(x) = mx. Pasa por el origen (0, 0).
- **Función afín:** f(x) = mx + b. Corta el eje y en b.

### Qué significa cada parte
- **m (pendiente):** cuánto cambia f(x) cuando x aumenta 1.
- **b (intercepto):** valor de f(x) cuando x = 0.

### Ejemplo de la vida diaria
Un plan de celular cuesta $5000 fijos al mes más $100 por minuto extra:
f(x) = 100x + 5000
- f(0) = 5000 (aunque no hables, pagas el fijo)
- f(20) = 100·20 + 5000 = 7000

### Para leer una función
Siempre identifica:
1. ¿Cuál es el costo fijo (b)?
2. ¿Cuál es el costo por unidad (m)?
3. Reemplaza el valor de x que te piden.
""",
    },
}

def obtener_guia(oa):
    return GUIAS.get(oa)