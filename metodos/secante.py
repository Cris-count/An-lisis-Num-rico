"""
Método de la Secante: x_{n+1} = x_n - f(x_n)(x_n - x_{n-1})/(f(x_n) - f(x_{n-1})).
No requiere derivada; orden de convergencia ~1.618.
"""
import numpy as np


def secante(
    x0: float,
    x1: float,
    f: callable,
    tol: float = 1e-9,
    max_iter: int = 100,
    retornar_eval_count: bool = False,
) -> tuple:
    """
    Secante: x_{n+1} = x_n - f(x_n)*(x_n - x_{n-1})/(f(x_n) - f(x_{n-1})).
    Si retornar_eval_count=True, retorna (iteraciones, raíz, mensaje, num_eval_f).
    Si no, retorna (iteraciones, raíz, mensaje) con formato estándar de iteraciones
    (n, x_n, f(x_n), error_abs, error_rel) para compatibilidad con Newton.
    """
    iteraciones = []
    eval_count = 0

    x_prev = x0
    x = x1
    f_prev = f(x0)
    eval_count += 1

    for n in range(1, max_iter + 1):
        fx = f(x)
        eval_count += 1

        denom = fx - f_prev
        if abs(denom) < 1e-15:
            if retornar_eval_count:
                iteraciones.append({
                    "n": n, "x_nm1": x_prev, "x_n": x,
                    "f(x_nm1)": f_prev, "f(x_n)": fx,
                    "x_np1": None, "error": None, "error_rel": None,
                })
                return iteraciones, None, "f(x_n) - f(x_{n-1}) ≈ 0.", eval_count
            iteraciones.append({
                "n": n, "x_n": x, "f(x_n)": fx,
                "error_abs": None, "error_rel": None,
            })
            return iteraciones, None, "Denominador f(x_n)-f(x_{n-1}) ≈ 0."

        x_next = x - fx * (x - x_prev) / denom
        error = abs(x_next - x)
        error_rel = (error / abs(x)) if x != 0 else None

        if retornar_eval_count:
            iteraciones.append({
                "n": n,
                "x_nm1": x_prev,
                "x_n": x,
                "f(x_nm1)": f_prev,
                "f(x_n)": fx,
                "x_np1": x_next,
                "error": error,
                "error_rel": error_rel,
            })
        else:
            iteraciones.append({
                "n": n, "x_n": x, "f(x_n)": fx,
                "error_abs": error, "error_rel": error_rel,
            })

        if error < tol:
            msg = f"Convergencia por tolerancia (n={n})."
            if retornar_eval_count:
                return iteraciones, x_next, msg, eval_count
            return iteraciones, x_next, msg
        if abs(fx) < tol:
            msg = f"Convergencia por |f(x)| < tol (n={n})."
            if retornar_eval_count:
                return iteraciones, x, msg, eval_count
            return iteraciones, x, msg

        x_prev, x = x, x_next
        f_prev = fx

    msg = f"Límite de {max_iter} iteraciones alcanzado."
    if retornar_eval_count:
        return iteraciones, x_prev, msg, eval_count
    return iteraciones, x_prev, msg


def recta_secante(x0: float, y0: float, x1: float, y1: float, x_plot: np.ndarray) -> np.ndarray:
    """Recta que pasa por (x0,y0) y (x1,y1): y = y0 + (y1-y0)/(x1-x0)*(x - x0)."""
    if abs(x1 - x0) < 1e-15:
        return np.full_like(x_plot, y0)
    return y0 + (y1 - y0) / (x1 - x0) * (x_plot - x0)
