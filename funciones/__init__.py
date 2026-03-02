# Funciones de los problemas (f, g, T, etc.)
from .definiciones import (
    f_polinomio_cubico,
    T_cache,
    f_cache,
    g_punto_fijo,
    g_prime_punto_fijo,
    f_newton_concurrencia,
    f_prime_newton_concurrencia,
    f_secante_escalabilidad,
    f_prime_secante_escalabilidad,
)

__all__ = [
    "f_polinomio_cubico",
    "T_cache",
    "f_cache",
    "g_punto_fijo",
    "g_prime_punto_fijo",
    "f_newton_concurrencia",
    "f_prime_newton_concurrencia",
    "f_secante_escalabilidad",
    "f_prime_secante_escalabilidad",
]
