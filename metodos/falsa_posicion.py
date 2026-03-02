"""
Método de Falsa Posición (Regula Falsi) para f(x)=0 en [a, b].
Cada iteración: c = b - f(b)*(b-a)/(f(b)-f(a)), luego se reduce el intervalo.
"""


def falsa_posicion(a: float, b: float, f: callable, tol: float = 1e-6, max_iter: int = 100) -> tuple:
    """
    Método de falsa posición para f(x)=0 en [a, b].
    f: callable de una variable.
    Retorna: (lista de iteraciones, raíz o None, mensaje).
    """
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        return [], None, "Error: f(a) y f(b) deben tener signos opuestos. No se puede aplicar falsa posición en este intervalo."

    iteraciones = []
    c_prev = None

    for n in range(1, max_iter + 1):
        denom = fb - fa
        if abs(denom) < 1e-15:
            c = (a + b) / 2
        else:
            c = b - fb * (b - a) / denom

        fc = f(c)

        error_abs = abs(c - c_prev) if c_prev is not None else None
        error_rel = (error_abs / abs(c)) if (c_prev is not None and c != 0) else None

        iteraciones.append({
            "n": n,
            "a": a,
            "b": b,
            "c": c,
            "f(c)": fc,
            "error_abs": error_abs,
            "error_rel": error_rel,
        })

        if c_prev is not None and error_abs is not None and (error_abs < tol or (error_rel is not None and error_rel < tol)):
            return iteraciones, c, f"Convergencia por tolerancia (n={n})."

        if abs(fc) < tol:
            return iteraciones, c, f"Convergencia por |f(c)| < tol (n={n})."

        if fa * fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc

        c_prev = c

    return iteraciones, c_prev, f"Límite de {max_iter} iteraciones alcanzado."
