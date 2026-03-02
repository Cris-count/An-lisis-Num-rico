"""
Método de Bisección para f(x)=0 en [a, b].
Cada iteración: punto medio c = (a+b)/2, se reduce el intervalo según el signo de f(c).
"""


def biseccion(a: float, b: float, f: callable, tol: float = 1e-6, max_iter: int = 100) -> tuple:
    """
    Método de bisección para f(x)=0 en [a, b].
    f: callable de una variable.
    Retorna: (lista de iteraciones, raíz o None, mensaje).
    Cada iteración: dict con n, a, b, c, f(c), error_abs, error_rel.
    """
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        return [], None, "Error: f(a) y f(b) deben tener signos opuestos. No se puede aplicar bisección en este intervalo."

    iteraciones = []
    c_prev = None

    for n in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)

        error_abs = abs(c - c_prev) if c_prev is not None else (float("inf") if n > 1 else None)
        error_rel = (error_abs / abs(c)) if (c_prev is not None and c != 0) else None
        if error_abs is not None and error_abs == float("inf"):
            error_abs = None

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
