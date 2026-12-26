# validador.py
import sympy as sp
import re

def normalizar(texto):
    """Convierte texto matemático escolar (², ^, **) a expresión SymPy."""
    t = str(texto).strip()
    # Símbolos de multiplicación y potencias escolares
    t = t.replace("²", "**2").replace("³", "**3").replace("⁴", "**4")
    t = t.replace("·", "*").replace("×", "*").replace("÷", "/")
    # Limpieza de moneda y separadores de miles
    t = t.replace("$", "").replace(".", "")
    # Insertar multiplicación implícita: 4x -> 4*x, 4(x+1) -> 4*(x+1), )( -> )*(
    t = re.sub(r'(\d)\s*([a-zA-Z\(])', r'\1*\2', t)
    t = re.sub(r'([a-zA-Z\)])\s*(\()', r'\1*\2', t)
    t = re.sub(r'(\))\s*(\d|[a-zA-Z])', r'\1*\2', t)
    return sp.sympify(t)

def respuestas_equivalentes(respuesta_estudiante, respuesta_correcta):
    est = str(respuesta_estudiante).strip()
    cor = str(respuesta_correcta).strip()

    # Caso sistemas "x=3, y=5"
    if "x=" in cor and "y=" in cor:
        num = lambda s: re.findall(r"-?\d+", s)
        if num(est) == num(cor):
            return True, "¡Correcto!"
        return False, "La expresión no es equivalente."

    try:
        e = normalizar(est)
        c = normalizar(cor)
        if sp.simplify(e - c) == 0:
            return True, "¡Correcto!"
    except Exception:
        return False, "No se pudo interpretar la expresión. Revisa la sintaxis."

    return False, "La expresión no es equivalente."

def diagnosticar_error(respuesta_estudiante, item):
    for err, explicacion in item.errores_comunes.items():
        try:
            if sp.simplify(normalizar(respuesta_estudiante) - normalizar(err)) == 0:
                return explicacion
        except Exception:
            continue
    return "No detectamos el error conceptual exacto. Revisa los pasos sugeridos."