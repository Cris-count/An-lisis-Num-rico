"""Tema visual 3D con fondo azul oscuro y alto contraste."""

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
    # Paleta azul oscuro con buen contraste
    fondo = "#0f172a"           # azul muy oscuro (fondo principal)
    panel = "#1e293b"           # azul oscuro (paneles/cards)
    panel_sombra = "#0c1222"    # borde sombra
    texto = "#f1f5f9"           # blanco grisáceo (texto principal)
    texto_muted = "#94a3b8"     # gris claro (secundario)
    borde = "#334155"           # borde visible sobre oscuro
    borde_oscuro = "#475569"
    acento = "#3b82f6"          # azul brillante (botones)
    acento_oscuro = "#1d4ed8"   # azul más oscuro (pressed/sombra)
    acento_hover = "#60a5fa"    # azul claro (hover)
    acento_suave = "#1e3a5f"    # para focus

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
        # Áreas de texto (ScrolledText) con fondo y texto acorde al tema oscuro
        root.option_add("*Text.Background", panel)
        root.option_add("*Text.Foreground", texto)
    except tk.TclError:
        pass

    # --- Frames ---
    style.configure("TFrame", background=fondo)

    # --- Labelframes: cards sobre fondo oscuro ---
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

    # --- Etiquetas: texto claro sobre oscuro ---
    style.configure("TLabel", background=fondo, foreground=texto)

    # --- Separadores ---
    style.configure("TSeparator", background=borde)

    # --- Entradas: campo oscuro, texto claro ---
    style.configure(
        "TEntry",
        fieldbackground=panel,
        foreground=texto,
        insertcolor=texto,
        bordercolor=borde_oscuro,
        relief="solid",
        borderwidth=2,
    )

    # --- Botones: acento brillante ---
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

    # --- Treeview: filas oscuras, texto claro ---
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

    # --- Scrollbars ---
    style.configure(
        "Vertical.TScrollbar",
        background=borde_oscuro,
        bordercolor=borde,
        troughcolor=fondo,
        arrowcolor=texto,
    )

    # --- PanedWindow ---
    style.configure("TPanedwindow", background=fondo)

