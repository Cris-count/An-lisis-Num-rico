"""Tema visual con fondo azul oscuro y alto contraste para la GUI."""

import tkinter as tk
from tkinter import ttk

# Colores del tema (para usar en animaciones y widgets)
COLOR_FONDO = "#0f172a"
COLOR_PANEL = "#1e293b"


def _animar_resalte(widget: tk.Misc, color_original: str, color_resalte: str, ms: int = 120) -> None:
    """Animación sutil: un breve resalte de color y vuelta (pocas animaciones)."""
    try:
        if isinstance(widget, tk.Widget) and "bg" in widget.keys():
            widget.configure(bg=color_resalte)
            widget.after(ms, lambda: widget.configure(bg=color_original))
    except (tk.TclError, AttributeError):
        pass


def animar_entrada_frame(frame: tk.Misc, color_fondo: str = "#0f172a") -> None:
    """Resalte suave al mostrar la ventana (una sola vez)."""
    _animar_resalte(frame, color_fondo, "#1e3a5f", 180)


def animar_resultado(widget: tk.Misc, color_fondo: str = "#1e293b") -> None:
    """Resalte breve en el área de resultado tras calcular."""
    _animar_resalte(widget, color_fondo, "#334155", 150)


def aplicar_tema_moderno(root: tk.Misc) -> None:
    """
    Tema con fondo azul oscuro y contraste: paneles más claros, texto claro,
    botones de acento y pocas animaciones.
    """
    fondo = COLOR_FONDO
    panel = COLOR_PANEL
    texto = "#f1f5f9"
    texto_muted = "#94a3b8"
    borde = "#334155"
    borde_oscuro = "#475569"
    acento = "#3b82f6"
    acento_oscuro = "#1d4ed8"
    acento_hover = "#60a5fa"
    acento_suave = "#1e3a5f"

    try:
        root.configure(bg=fondo)
    except tk.TclError:
        pass

    style = ttk.Style(root)
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass

    try:
        root.option_add("*Font", "{Segoe UI} 10")
        root.option_add("*Text.Background", panel)
        root.option_add("*Text.Foreground", texto)
    except tk.TclError:
        pass

    style.configure("TFrame", background=fondo)
    style.configure(
        "TLabelframe",
        background=panel,
        bordercolor=borde,
        relief="solid",
        borderwidth=2,
    )
    style.configure(
        "TLabelframe.Label",
        background=panel,
        foreground=texto_muted,
        font=("Segoe UI", 9, "bold"),
    )
    style.configure("TLabel", background=fondo, foreground=texto)
    style.configure("TSeparator", background=borde)
    style.configure(
        "TEntry",
        fieldbackground=panel,
        foreground=texto,
        insertcolor=texto,
        bordercolor=borde_oscuro,
        relief="solid",
        borderwidth=2,
    )
    style.configure(
        "TButton",
        background=acento,
        foreground="white",
        borderwidth=2,
        bordercolor=acento_oscuro,
        focusthickness=3,
        focuscolor=acento_suave,
        padding=(14, 8),
    )
    style.map(
        "TButton",
        background=[
            ("disabled", "#475569"),
            ("pressed", acento_oscuro),
            ("active", acento_hover),
        ],
        bordercolor=[
            ("pressed", acento_oscuro),
            ("active", acento_oscuro),
        ],
        foreground=[("disabled", texto_muted)],
    )
    style.configure(
        "Treeview",
        background=panel,
        foreground=texto,
        fieldbackground=panel,
        bordercolor=borde,
        rowheight=24,
    )
    style.configure(
        "Treeview.Heading",
        background="#334155",
        foreground=texto,
        bordercolor=borde,
        relief="solid",
        borderwidth=1,
        font=("Segoe UI", 9, "bold"),
    )
    style.configure(
        "Vertical.TScrollbar",
        background=borde_oscuro,
        bordercolor=borde,
        troughcolor=fondo,
        arrowcolor=texto,
    )
    style.configure("TPanedwindow", background=fondo)
