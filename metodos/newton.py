"""
Método de Newton-Raphson: x_{n+1} = x_n - f(x_n)/f'(x_n).
Convergencia cuadrática cuando f'(x) ≠ 0 en la raíz.
"""
import numpy as np


def newton_raphson(
    x0: float,
    f: callable,
    f_prime: callable,
    tol: float = 1e-10,
    max_iter: int = 100,
) -> tuple:
    """
    Newton-Raphson: x_{n+1} = x_n - f(x_n)/f'(x_n).
    Valida f'(x_n) ≠ 0 en cada iteración.
    Retorna: (lista de dict con n, x_n, f(x_n), f'(x_n), error_abs, error_rel), raíz, mensaje.
    """
    iteraciones = []
    x = x0
    x_prev = None

    for n in range(1, max_iter + 1):
        fx = f(x)
        fpx = f_prime(x)

        if abs(fpx) < 1e-15:
            iteraciones.append({
                "n": n, "x_n": x, "f(x_n)": fx, "f'(x_n)": fpx,
                "error_abs": None, "error_rel": None,
            })
            return iteraciones, None, f"f'(x_{n}) ≈ 0: no se puede continuar (división por cero)."

        error_abs = abs(x - x_prev) if x_prev is not None else None
        error_rel = (error_abs / abs(x)) if (x_prev is not None and x != 0) else None

        iteraciones.append({
            "n": n,
            "x_n": x,
            "f(x_n)": fx,
            "f'(x_n)": fpx,
            "error_abs": error_abs,
            "error_rel": error_rel,
        })

        if x_prev is not None and error_abs is not None and (error_abs < tol or (error_rel is not None and error_rel < tol)):
            return iteraciones, x, f"Convergencia por tolerancia (n={n})."
        if abs(fx) < tol:
            return iteraciones, x, f"Convergencia por |f(x)| < tol (n={n})."

        x_prev = x
        x = x - fx / fpx

    return iteraciones, x_prev, f"Límite de {max_iter} iteraciones alcanzado."


def ecuacion_tangente(x_n: float, x_plot: np.ndarray, f: callable, f_prime: callable) -> np.ndarray:
    """Tangente en x_n: y = f(x_n) + f'(x_n)(x - x_n)."""
    return f(x_n) + f_prime(x_n) * (x_plot - x_n)
