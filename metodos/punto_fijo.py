"""
Método de Punto Fijo: x_{n+1} = g(x_n).
Convergencia cuando |g'(x)| < 1 en el dominio de interés.
"""
import numpy as np


def punto_fijo(
    x0: float,
    g: callable,
    tol: float = 1e-8,
    max_iter: int = 500,
    limite_div: float = 1e6,
    g_prime: callable = None,
) -> tuple:
    """
    Iteración de punto fijo: x_{n+1} = g(x_n).
    g: callable. Opcional g_prime para incluir |g'(x_n)| en las iteraciones.
    Retorna: (lista de dict con n, x_n, g(x_n), |x_n - g(x_n)|, error_rel), raíz o None, mensaje.
    """
    iteraciones = []
    x = x0

    for n in range(max_iter):
        gx = g(x)
        diferencia = abs(x - gx)
        error_rel = (diferencia / abs(gx)) if gx != 0 else (float("inf") if diferencia > 0 else 0.0)
        gp = g_prime(x) if g_prime is not None else None

        iteraciones.append({
            "n": n + 1,
            "x_n": x,
            "g_x_n": gx,
            "|x_n - g(x_n)|": diferencia,
            "error_rel": error_rel if error_rel != float("inf") else None,
            "|g'(x_n)|": abs(gp) if gp is not None else None,
        })

        if diferencia < tol or (error_rel is not None and error_rel != float("inf") and error_rel < tol):
            return iteraciones, gx, f"Convergencia por tolerancia (n={n + 1})."

        if abs(x) > limite_div:
            return iteraciones, None, f"Divergencia detectada: |x_{n + 1}| > {limite_div:.0e}."

        x = gx

    return iteraciones, x, f"Límite de {max_iter} iteraciones alcanzado."


def verificar_convergencia(
    g_prime: callable,
    x_min: float = 0.0,
    x_max: float = 3.0,
    n_puntos: int = 100,
) -> tuple:
    """
    Verifica que |g'(x)| < 1 en un rango.
    Retorna (cumple: bool, max_|g'|: float, mensaje: str).
    """
    max_gp = 0.0
    for i in range(n_puntos + 1):
        x = x_min + (x_max - x_min) * i / n_puntos
        gp = abs(g_prime(x))
        if gp > max_gp:
            max_gp = gp
    cumple = max_gp < 1.0
    msg = (
        f"En [{x_min}, {x_max}]: max|g'(x)| = {max_gp:.6f} < 1 → Condición de convergencia SÍ se cumple."
        if cumple
        else f"En [{x_min}, {x_max}]: max|g'(x)| = {max_gp:.6f} ≥ 1 → Convergencia no garantizada."
    )
    return cumple, max_gp, msg


def construir_cobweb(iteraciones: list) -> tuple:
    """
    Construye listas para dibujar el diagrama de telaraña (cobweb).
    Retorna (lista_x_lineas, lista_y_lineas) cada una es lista de arrays.
    """
    if not iteraciones:
        return [], []

    xs_lineas = []
    ys_lineas = []
    for it in iteraciones:
        xn = it["x_n"]
        gxn = it["g_x_n"]
        xs_lineas.append(np.array([xn, xn]))
        ys_lineas.append(np.array([xn, gxn]))
        xs_lineas.append(np.array([xn, gxn]))
        ys_lineas.append(np.array([gxn, gxn]))

    return xs_lineas, ys_lineas
