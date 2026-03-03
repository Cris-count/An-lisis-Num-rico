"""
Ventana principal: pantalla de inicio tipo juego y lanzador de métodos numéricos.
Primero se muestra una pantalla con botón Iniciar; al pulsarlo aparece el menú de métodos.
"""
import tkinter as tk
from tkinter import ttk

# Importar las apps desde los módulos de interfaz (mismo paquete)
from .app_biseccion import AppBiseccion
from .app_falsa_posicion import AppFalsaPosicion
from .app_punto_fijo import AppPuntoFijo
from .app_newton import AppNewtonRaphson
from .app_secante import AppSecante
from .tema import aplicar_tema_moderno, animar_entrada_frame


def _crear_pantalla_inicio(root, al_pulsar_iniciar):
    """Crea el frame de la pantalla de inicio (título + botón Iniciar)."""
    frame = ttk.Frame(root, padding=40)
    ttk.Label(
        frame,
        text="Métodos Numéricos",
        font=("{Segoe UI}", 22, "bold"),
    ).pack(pady=(40, 8))
    ttk.Label(
        frame,
        text="Raíces de ecuaciones",
        font=("{Segoe UI}", 12),
        foreground="gray",
    ).pack(pady=(0, 50))
    ttk.Button(
        frame,
        text="Iniciar",
        command=al_pulsar_iniciar,
    ).pack(pady=20, ipadx=30, ipady=12)
    return frame


def _crear_pantalla_principal(root):
    """Crea el frame del menú con los botones de cada método."""
    frame = ttk.Frame(root, padding=25)
    ttk.Label(frame, text="Seleccione un método numérico:", font=("{Segoe UI}", 11)).pack(pady=(0, 20))

    ttk.Button(
        frame,
        text="Bisección (factor de carga óptimo en caché)",
        command=lambda: AppBiseccion().mainloop(),
    ).pack(fill=tk.X, pady=6)

    ttk.Button(
        frame,
        text="Bisección y Falsa Posición (polinomio)",
        command=lambda: AppFalsaPosicion().mainloop(),
    ).pack(fill=tk.X, pady=6)

    ttk.Button(
        frame,
        text="Punto Fijo (crecimiento base de datos)",
        command=lambda: AppPuntoFijo().mainloop(),
    ).pack(fill=tk.X, pady=6)

    ttk.Button(
        frame,
        text="Newton-Raphson (concurrencia)",
        command=lambda: AppNewtonRaphson().mainloop(),
    ).pack(fill=tk.X, pady=6)

    ttk.Button(
        frame,
        text="Secante (escalabilidad)",
        command=lambda: AppSecante().mainloop(),
    ).pack(fill=tk.X, pady=6)

    ttk.Separator(frame, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=15)
    ttk.Label(frame, text="Cada ventana se ejecuta de forma independiente.", font=("{Segoe UI}", 9), foreground="gray").pack()
    return frame


def main_gui():
    """Abre la ventana: primero pantalla de inicio, al pulsar Iniciar se muestra el menú de métodos."""
    root = tk.Tk()
    root.title("Métodos Numéricos - Raíces de ecuaciones")
    root.geometry("480x420")
    root.minsize(400, 380)

    aplicar_tema_moderno(root)

    frame_principal = _crear_pantalla_principal(root)

    def mostrar_principal():
        frame_inicio.pack_forget()
        frame_principal.pack(fill=tk.BOTH, expand=True)
        root.after(80, lambda: animar_entrada_frame(root, "#0f172a"))

    frame_inicio = _crear_pantalla_inicio(root, mostrar_principal)
    frame_inicio.pack(fill=tk.BOTH, expand=True)
    root.mainloop()


if __name__ == "__main__":
    main_gui()
