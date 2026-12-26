# generador.py — 1° Medio, Álgebra y Funciones con contexto cotidiano chileno (corregido)
import random
import hashlib
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
import sympy as sp

x = sp.Symbol('x')

@dataclass
class Item:
    id: str
    oa: str
    tema: str
    dificultad: int
    tipo: str
    enunciado: str
    pasos: List[str]
    respuesta: str
    errores_comunes: Dict[str, str]
    imagen_ctx: Optional[str] = None
    personaje_pista: str = "tutor_busto.png"
    meta: Dict[str, Any] = field(default_factory=dict)

def _id(prefijo, params):
    h = hashlib.md5(str(params).encode()).hexdigest()[:6]
    return f"{prefijo}-{h}"

def _bello(expr):
    """Convierte expresión SymPy a formato legible: x**2 -> x², * -> yuxtaposición."""
    s = str(expr)
    s = s.replace("**", "^")
    s = s.replace("^2", "²").replace("^3", "³")
    # quitar asteriscos entre coeficiente y variable: 10*x -> 10x
    import re
    s = re.sub(r'(\d)\*([a-z])', r'\1\2', s)
    s = re.sub(r'\)\*([a-z])', r')\1', s)
    s = s.replace("*", "·")
    return s

# ─────────────────────────────────────────────
# OA 3 · PRODUCTOS NOTABLES
# ─────────────────────────────────────────────

def cuadrado_binomio(dificultad=None):
    if dificultad is None:
        dificultad = random.choices([1, 2, 3], weights=[3, 4, 2])[0]

    if dificultad == 1:
        a, b = 1, random.randint(1, 9)
    elif dificultad == 2:
        a, b = random.randint(2, 6), random.randint(1, 9)
    else:
        a, b = random.randint(2, 9), random.randint(1, 12)

    signo = random.choice(['+', '-'])
    b_real = b if signo == '+' else -b
    expr = (a*x + b_real) ** 2
    desarrollado = sp.expand(expr)
    a_str = f"{a}x" if a > 1 else "x"

    enunciado = (
        f"El patio cuadrado de la casa de la abuela mide "
        f"({a_str} {signo} {b}) metros por lado. ¿Cuál es su área total?"
    )

    pasos = [
        f"El área de un cuadrado es lado × lado = ({a_str} {signo} {b})²",
        f"Aplica (u + v)² = u² + 2uv + v²",
        f"u² = ({a_str})² = {a**2}x²",
        f"2uv = 2 · ({a_str}) · ({b_real}) = {2*a*b_real}x",
        f"v² = ({b_real})² = {b_real**2}",
        f"Área total: {_bello(desarrollado)} m²",
    ]

    error_sin_central = sp.expand((a*x)**2 + b_real**2)
    error_signo = sp.expand((a*x)**2 - 2*a*b_real*x + b_real**2)

    errores = {
        str(error_sin_central):
            "¡Casi! Me colé el término del medio. Acuérdate de 2ab: (a+b)² = a² + 2ab + b².",
        str(error_signo):
            "Revisa el signo del término central: 2·(a)·(b) debe llevar el mismo signo de b.",
    }

    return Item(
        id=_id("PN-CB", [a, b, signo]),
        oa="OA3", tema="Productos notables",
        dificultad=dificultad, tipo="respuesta_corta",
        enunciado=enunciado, pasos=pasos,
        respuesta=str(desarrollado),
        errores_comunes=errores,
        imagen_ctx="patio.png",
        meta={"a": a, "b": b, "signo": signo},
    )


def suma_por_diferencia(dificultad=None):
    if dificultad is None:
        dificultad = random.choices([1, 2, 3], weights=[3, 4, 2])[0]
    a = random.randint(1, 9) if dificultad >= 2 else 1
    b = random.randint(1, 9)
    a_str = f"{a}x" if a > 1 else "x"
    expr = sp.expand((a*x + b) * (a*x - b))

    enunciado = (
        f"En el patio, se quiere calcular el área de un terreno rectangular "
        f"cuyo largo mide ({a_str} + {b}) m y cuyo ancho mide ({a_str} - {b}) m. "
        f"¿Cuál es el área?"
    )

    pasos = [
        "Es un producto de la forma (u + v)(u - v) = u² - v²",
        f"u = {a_str}, v = {b}",
        f"u² = {a**2}x²,  v² = {b**2}",
        f"Área: {_bello(expr)} m²",
    ]

    errores = {
        str(sp.expand((a*x)**2 + b**2)):
            "La suma por diferencia da u² − v², no u² + v². El segundo término es negativo.",
        str(sp.expand((a*x + b)**2)):
            "Esto es una suma por diferencia, no un cuadrado de binomio. No hay término 2ab.",
    }

    return Item(
        id=_id("PN-SD", [a, b]),
        oa="OA3", tema="Productos notables",
        dificultad=dificultad, tipo="respuesta_corta",
        enunciado=enunciado, pasos=pasos,
        respuesta=str(expr),
        errores_comunes=errores,
        imagen_ctx="patio.png",
        meta={"a": a, "b": b},
    )


def factor_comun(dificultad=None):
    if dificultad is None:
        dificultad = random.choices([1, 2, 3], weights=[3, 3, 3])[0]
    c = random.randint(2, 5)
    a = random.randint(2, 4)
    b = random.randint(2, 4)
    n = random.randint(1, 2)

    expr = sp.expand(c * x**n * (a*x + b))
    factorizado = sp.factor(expr)

    # Factor común real calculado con gcd de coeficientes
    coefs = [int(t.as_coeff_Mul()[0]) for t in expr.as_ordered_terms()]
    gcd_coef = abs(sp.gcd(coefs)) if coefs else c

    enunciado = (
        f"En el kiosco del colegio, el precio de los lápices y cuadernos depende de x. "
        f"El costo total de una compra está dado por {_bello(expr)}. "
        f"Factoriza la expresión para descubrir el factor común."
    )

    pasos = [
        f"Busca el máximo factor común de los coeficientes: {gcd_coef}",
        f"Busca el factor común en las potencias de x: x^{n}",
        f"Extrae {gcd_coef}·x^{n} de cada término",
        f"Resultado: {_bello(factorizado)}",
    ]

    errores = {
        str(sp.expand(c * x**n * (a*x))):
            "El factor común se extrae de TODOS los términos. Si un término queda igual al factor, vale 1, no 0.",
    }

    return Item(
        id=_id("FAC-FC", [c, a, b, n]),
        oa="OA3", tema="Factorización",
        dificultad=dificultad, tipo="respuesta_corta",
        enunciado=enunciado, pasos=pasos,
        respuesta=str(factorizado),
        errores_comunes=errores,
        imagen_ctx="kiosco.png",
        meta={"c": c, "a": a, "b": b, "n": n},
    )


def trinomio_cuadrado_perfecto(dificultad=None):
    if dificultad is None:
        dificultad = random.choices([1, 2, 3], weights=[3, 4, 2])[0]
    a = random.randint(1, 5)
    b = random.randint(1, 9)
    signo = random.choice(['+', '-'])
    b_real = b if signo == '+' else -b
    expr = sp.expand((a*x + b_real) ** 2)
    factorizado = sp.factor(expr)

    enunciado = (
        f"El área de un letrero cuadrado del kiosco está expresada por el trinomio {_bello(expr)}. "
        f"Factorízalo para encontrar la medida de su lado."
    )

    pasos = [
        "Verifica si el primer y último término son cuadrados perfectos",
        f"{a**2}x² = ({a}x)²,  {b**2} = ({b})²",
        f"Verifica el término central: 2·({a}x)·({b_real}) = {2*a*b_real}x",
        f"Resultado: {_bello(factorizado)}",
    ]

    errores = {
        str(sp.expand((a*x + b_real) * (a*x + b_real + 1))):
            "Este trinomio SÍ es cuadrado perfecto: los dos binomios deben tener el mismo número.",
    }

    return Item(
        id=_id("FAC-TCP", [a, b, signo]),
        oa="OA3", tema="Factorización",
        dificultad=dificultad, tipo="respuesta_corta",
        enunciado=enunciado, pasos=pasos,
        respuesta=str(factorizado),
        errores_comunes=errores,
        imagen_ctx="kiosco.png",
        meta={"a": a, "b": b, "signo": signo},
    )


def diferencia_cuadrados(dificultad=None):
    if dificultad is None:
        dificultad = random.choices([1, 2, 3], weights=[3, 4, 2])[0]
    a = random.randint(2, 9)
    b = random.randint(2, 9)
    expr = sp.expand(a**2 * x**2 - b**2)
    factorizado = sp.factor(expr)

    enunciado = (
        f"Un cuadrado del patio tiene área {a**2}x² y se le recorta un cuadrado pequeño "
        f"de área {b**2}. ¿Cómo se factoriza el área restante {_bello(expr)}?"
    )

    pasos = [
        f"Reconoce u² − v²: ({a}x)² − ({b})²",
        "Aplica u² − v² = (u + v)(u − v)",
        f"Resultado: {_bello(factorizado)}",
    ]

    errores = {
        str(sp.expand((a*x - b)**2)):
            "Es una DIFERENCIA de cuadrados, no un cuadrado de binomio. Se factoriza como suma por diferencia.",
    }

    return Item(
        id=_id("FAC-DC", [a, b]),
        oa="OA3", tema="Factorización",
        dificultad=dificultad, tipo="respuesta_corta",
        enunciado=enunciado, pasos=pasos,
        respuesta=str(factorizado),
        errores_comunes=errores,
        imagen_ctx="patio.png",
        meta={"a": a, "b": b},
    )


def trinomio_x2_bx_c(dificultad=None):
    if dificultad is None:
        dificultad = random.choices([1, 2, 3], weights=[3, 4, 2])[0]
    p = random.randint(1, 9)
    q = random.randint(1, 9)
    sp_sign = random.choice(['+', '-'])
    sq_sign = random.choice(['+', '-'])
    p_real = p if sp_sign == '+' else -p
    q_real = q if sq_sign == '+' else -q
    b = p_real + q_real
    c = p_real * q_real
    expr = sp.expand(x**2 + b*x + c)
    factorizado = sp.factor(expr)

    enunciado = (
        f"En la feria, el costo de x kilos de manzanas y peras combinados está dado por "
        f"la expresión {_bello(expr)}. Factorízala para encontrar los precios unitarios."
    )

    pasos = [
        f"Buscamos dos números que sumen {b} y multipliquen {c}",
        f"Esos números son {p_real} y {q_real}",
        f"Resultado: {_bello(factorizado)}",
    ]

    errores = {
        str(sp.expand((x + p_real) * (x + q_real + 1))):
            f"Los números deben sumar {b} y multiplicar {c}. Revisa ambas condiciones.",
    }

    return Item(
        id=_id("FAC-TX", [p, q, sp_sign, sq_sign]),
        oa="OA3", tema="Factorización",
        dificultad=dificultad, tipo="respuesta_corta",
        enunciado=enunciado, pasos=pasos,
        respuesta=str(factorizado),
        errores_comunes=errores,
        imagen_ctx="feria.png",
        meta={"p": p_real, "q": q_real},
    )


# ─────────────────────────────────────────────
# OA 4 · ECUACIONES Y SISTEMAS
# ─────────────────────────────────────────────

def ecuacion_lineal(dificultad=None):
    if dificultad is None:
        dificultad = random.choices([1, 2, 3], weights=[3, 4, 2])[0]
    a = random.randint(2, 5)
    b = random.randint(-9, 9)
    c = random.randint(-9, 9)
    x_val = random.randint(2, 9)
    d = a * (x_val + b) + c

    lhs = f"{a}(x {'+' if b>=0 else '-'} {abs(b)}) {'+' if c>=0 else '-'} {abs(c)}"
    enunciado = (
        f"Para ir al colegio, la micro cuesta x pesos. Si un pasaje especial cuesta "
        f"{lhs} y en total pagas ${d}, ¿cuánto vale x?"
    )

    pasos = [
        f"Distribuye: {a}x + ({a}·{b}) + {c} = {d}",
        "Simplifica los términos constantes",
        "Despeja x",
        f"x = {x_val}",
    ]

    errores = {
        str(x_val + b):
            f"Al distribuir {a} sobre el paréntesis, multiplica a ambos términos. Revisa la distribución.",
    }

    return Item(
        id=_id("ECL-LIN", [a, b, c, d]),
        oa="OA4", tema="Ecuaciones lineales",
        dificultad=dificultad, tipo="respuesta_corta",
        enunciado=enunciado, pasos=pasos,
        respuesta=str(x_val),
        errores_comunes=errores,
        imagen_ctx="micro.png",
        meta={"x": x_val},
    )


def sistema_2x2(dificultad=None):
    if dificultad is None:
        dificultad = random.choices([1, 2, 3], weights=[3, 4, 2])[0]
    x_val = random.randint(1, 9)
    y_val = random.randint(1, 9)
    S = x_val + y_val
    D = x_val - y_val

    enunciado = (
        f"En la feria compraste x kg de manzanas e y kg de peras. "
        f"Entre ambas frutas sumaste {S} kg, y la diferencia entre manzanas y peras fue {D} kg. "
        f"Resuelve el sistema: x + y = {S};  x - y = {D}"
    )

    pasos = [
        f"Suma ambas ecuaciones: 2x = {S + D}",
        f"Despeja x: x = {x_val}",
        f"Sustituye en la primera: y = {S} - {x_val} = {y_val}",
    ]

    errores = {
        f"x={y_val}, y={x_val}":
            "Los valores están invertidos. Al sumar las ecuaciones obtienes 2x = S + D.",
    }

    return Item(
        id=_id("SIS-2X2", [S, D]),
        oa="OA4", tema="Sistemas 2×2",
        dificultad=dificultad, tipo="respuesta_corta",
        enunciado=enunciado, pasos=pasos,
        respuesta=f"x={x_val}, y={y_val}",
        errores_comunes=errores,
        imagen_ctx="feria.png",
        meta={"x": x_val, "y": y_val},
    )


# ─────────────────────────────────────────────
# OA 5 · FUNCIONES LINEALES Y AFINES
# ─────────────────────────────────────────────

def interpretar_funcion_afin(dificultad=None):
    if dificultad is None:
        dificultad = random.choices([1, 2, 3], weights=[3, 4, 2])[0]
    m = random.choice([100, 200, 500, 1000])
    b = random.choice([5000, 8000, 10000])
    x_val = random.choice([10, 20, 50, 100])
    resultado = m * x_val + b

    enunciado = (
        f"El plan del celular cuesta ${b} fijos al mes más ${m} por cada minuto extra. "
        f"Si hablas {x_val} minutos extra, ¿cuánto pagas en total? "
        f"(Usa f(x) = {m}x + {b})"
    )

    pasos = [
        f"Reemplaza x = {x_val} en la función",
        f"f({x_val}) = {m} · {x_val} + {b}",
        f"f({x_val}) = {m * x_val} + {b}",
        f"Resultado: ${resultado}",
    ]

    errores = {
        str(b):
            "Olvidaste multiplicar la pendiente por el valor de x. Recuerda: f(x) = mx + b.",
        str(m * x_val):
            "Olvidaste sumar el costo fijo b.",
    }

    return Item(
        id=_id("FUN-AF", [m, b, x_val]),
        oa="OA5", tema="Funciones lineales y afines",
        dificultad=dificultad, tipo="respuesta_corta",
        enunciado=enunciado, pasos=pasos,
        respuesta=str(resultado),
        errores_comunes=errores,
        imagen_ctx="celular.png",
        meta={"m": m, "b": b, "x": x_val},
    )


GENERADORES = {
    "cuadrado_binomio": cuadrado_binomio,
    "suma_por_diferencia": suma_por_diferencia,
    "factor_comun": factor_comun,
    "trinomio_cuadrado_perfecto": trinomio_cuadrado_perfecto,
    "diferencia_cuadrados": diferencia_cuadrados,
    "trinomio_x2_bx_c": trinomio_x2_bx_c,
    "ecuacion_lineal": ecuacion_lineal,
    "sistema_2x2": sistema_2x2,
    "interpretar_funcion_afin": interpretar_funcion_afin,
}