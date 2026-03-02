"""
Pruebas básicas para los métodos numéricos.
Ejecutar desde la raíz del proyecto: python -m pytest tests/ -v
"""
import pytest
import sys
import os

# Añadir el directorio raíz del proyecto al path para importar metodos y funciones
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from metodos import biseccion, falsa_posicion, punto_fijo, newton_raphson, secante
from funciones import (
    f_polinomio_cubico,
    f_cache,
    g_punto_fijo,
    g_prime_punto_fijo,
    f_newton_concurrencia,
    f_prime_newton_concurrencia,
    f_secante_escalabilidad,
)


def test_biseccion_polinomio():
    """Bisección en f(x) = x³ - 6x² + 11x - 6.5 en [2, 4] debe convergir a una raíz."""
    iters, raiz, msg = biseccion(2.0, 4.0, f_polinomio_cubico, tol=1e-6, max_iter=100)
    assert raiz is not None
    assert abs(f_polinomio_cubico(raiz)) < 1e-4
    assert len(iters) >= 1


def test_falsa_posicion_polinomio():
    """Falsa posición en el mismo polinomio debe convergir."""
    iters, raiz, msg = falsa_posicion(2.0, 4.0, f_polinomio_cubico, tol=1e-6, max_iter=100)
    assert raiz is not None
    assert abs(f_polinomio_cubico(raiz)) < 1e-4


def test_biseccion_intervalo_invalido():
    """Bisección con f(a)*f(b) > 0 debe retornar raíz None."""
    iters, raiz, msg = biseccion(0.0, 1.0, f_polinomio_cubico, tol=1e-6, max_iter=50)
    assert raiz is None
    assert "signos opuestos" in msg.lower() or "Error" in msg


def test_punto_fijo_converge():
    """Punto fijo con g(x) = 0.5*cos(x)+1.5 y x0=1.0 debe convergir."""
    iters, raiz, msg = punto_fijo(1.0, g_punto_fijo, tol=1e-8, max_iter=500, g_prime=g_prime_punto_fijo)
    assert raiz is not None
    assert len(iters) >= 1


def test_newton_raphson_concurrencia():
    """Newton-Raphson en T(n)=n³-8n²+20n-16 con n0=3 debe convergir a una raíz."""
    iters, raiz, msg = newton_raphson(
        3.0, f_newton_concurrencia, f_prime_newton_concurrencia, tol=1e-10, max_iter=100
    )
    assert raiz is not None
    assert abs(f_newton_concurrencia(raiz)) < 1e-6


def test_secante_escalabilidad():
    """Secante en P(x)=x*exp(-x/2)-0.3 con x0=0.5, x1=1.0 debe convergir."""
    iters, raiz, msg = secante(0.5, 1.0, f_secante_escalabilidad, tol=1e-9, max_iter=100)
    assert raiz is not None
    assert abs(f_secante_escalabilidad(raiz)) < 1e-6


def test_secante_retorna_eval_count():
    """Secante con retornar_eval_count=True debe retornar 4 valores."""
    iters, raiz, msg, eval_count = secante(
        0.5, 1.0, f_secante_escalabilidad, tol=1e-9, max_iter=100, retornar_eval_count=True
    )
    assert isinstance(eval_count, int)
    assert eval_count >= 1
    if iters:
        assert "x_nm1" in iters[0] and "x_np1" in iters[0]
