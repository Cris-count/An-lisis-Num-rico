"""
Ventana principal: lanzador de aplicaciones de métodos numéricos.
Cada botón abre la ventana correspondiente (Bisección, Falsa Posición, Punto Fijo, Newton-Raphson, Secante).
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


def main_gui():
    """Abre la ventana principal con botones para cada método."""
    root = tk.Tk()
    root.title("Métodos Numéricos - Raíces de ecuaciones")
    root.geometry("420x380")
    root.minsize(400, 320)

    # Tema 3D e interactivo (azul/gris)
    aplicar_tema_moderno(root)

    frame = ttk.Frame(root, padding=25)
    frame.pack(fill=tk.BOTH, expand=True)

    # Resalte suave al abrir (una sola animación)
    root.after(80, lambda: animar_entrada_frame(root, "#0f172a"))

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

    root.mainloop()


if __name__ == "__main__":
    main_gui()
