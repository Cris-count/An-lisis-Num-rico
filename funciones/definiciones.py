"""
Definiciones de funciones para cada problema:
- Bisección/Falsa Posición (polinomio): f(x) = x³ - 6x² + 11x - 6.5
- Bisección (caché): T(λ), f(λ)=T'(λ) para factor de carga óptimo
- Punto Fijo: g(x) = 0.5·cos(x) + 1.5
- Newton-Raphson (concurrencia): T(n) = n³ - 8n² + 20n - 16
- Secante (escalabilidad): P(x) = x·e^(-x/2) - 0.3
"""
import math


# --- Bisección / Falsa Posición: f(x) = x³ - 6x² + 11x - 6.5 ---
def f_polinomio_cubico(x: float) -> float:
    """f(x) = x³ - 6x² + 11x - 6.5"""
    return x**3 - 6 * x**2 + 11 * x - 6.5


# --- Bisección (caché): T(λ) y f(λ)=T'(λ) ---
def T_cache(lambd: float) -> float:
    """Tiempo promedio de búsqueda T(λ) = 2.5 + 0.8λ² - 3.2λ + ln(λ+1)."""
    return 2.5 + 0.8 * lambd**2 - 3.2 * lambd + math.log(lambd + 1)


def f_cache(lambd: float) -> float:
    """Derivada T'(λ); raíz = factor de carga óptimo. f(λ) = 1.6λ - 3.2 + 1/(λ+1)."""
    return 1.6 * lambd - 3.2 + 1.0 / (lambd + 1)


# --- Punto Fijo: x = g(x) = 0.5·cos(x) + 1.5 ---
def g_punto_fijo(x: float) -> float:
    """g(x) = 0.5*cos(x) + 1.5 (forma de punto fijo x = g(x))."""
    return 0.5 * math.cos(x) + 1.5


def g_prime_punto_fijo(x: float) -> float:
    """Derivada: g'(x) = -0.5*sin(x)."""
    return -0.5 * math.sin(x)


# --- Newton-Raphson (concurrencia): T(n) = n³ - 8n² + 20n - 16 ---
def f_newton_concurrencia(x: float) -> float:
    """T(n): f(x) = x³ - 8x² + 20x - 16."""
    return x**3 - 8 * x**2 + 20 * x - 16


def f_prime_newton_concurrencia(x: float) -> float:
    """T'(x) = 3x² - 16x + 20."""
    return 3 * x**2 - 16 * x + 20


# --- Secante (escalabilidad): P(x) = x·e^(-x/2) - 0.3 ---
def f_secante_escalabilidad(x: float) -> float:
    """P(x) = x·e^(-x/2) - 0.3."""
    return x * math.exp(-x / 2) - 0.3


def f_prime_secante_escalabilidad(x: float) -> float:
    """P'(x) = e^(-x/2)(1 - x/2)."""
    return math.exp(-x / 2) * (1 - x / 2)
