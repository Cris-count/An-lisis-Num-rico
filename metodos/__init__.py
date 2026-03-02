# Métodos numéricos para búsqueda de raíces
from .biseccion import biseccion
from .falsa_posicion import falsa_posicion
from .punto_fijo import punto_fijo, verificar_convergencia, construir_cobweb
from .newton import newton_raphson, ecuacion_tangente
from .secante import secante, recta_secante

__all__ = [
    "biseccion",
    "falsa_posicion",
    "punto_fijo",
    "verificar_convergencia",
    "construir_cobweb",
    "newton_raphson",
    "ecuacion_tangente",
    "secante",
    "recta_secante",
]
