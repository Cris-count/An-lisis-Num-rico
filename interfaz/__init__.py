# Interfaz gráfica
from .gui_principal import main_gui
from .app_biseccion import AppBiseccion
from .app_falsa_posicion import AppFalsaPosicion
from .app_punto_fijo import AppPuntoFijo
from .app_newton import AppNewtonRaphson
from .app_secante import AppSecante

__all__ = ["main_gui", "AppBiseccion", "AppFalsaPosicion", "AppPuntoFijo", "AppNewtonRaphson", "AppSecante"]
