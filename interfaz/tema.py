"""Tema visual: modo oscuro y claro, con preferencia guardada."""

import tkinter as tk
from tkinter import ttk

# Colores del tema oscuro (por defecto)
COLOR_FONDO = "#0f172a"
COLOR_PANEL = "#1e293b"

# Colores tema claro (se asignan en aplicar_tema_claro)
COLOR_FONDO_CLARO = "#f8fafc"
COLOR_PANEL_CLARO = "#e2e8f0"

# Acentos estilo API (púrpura/magenta) para botón inicio
ACENTO_INDIGO = "#6366f1"
ACENTO_VIOLETA = "#8b5cf6"
ACENTO_MAGENTA = "#ec4899"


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


def _aplicar_colores(root, fondo, panel, texto, texto_muted, borde, borde_oscuro,
                     acento, acento_oscuro, acento_hover, acento_suave):
    """Aplica colores al root y a ttk.Style (factor común oscuro/claro)."""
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
    style.configure("TLabelframe", background=panel, bordercolor=borde, relief="solid", borderwidth=2)
    style.configure("TLabelframe.Label", background=panel, foreground=texto_muted, font=("Segoe UI", 9, "bold"))
    style.configure("TLabel", background=fondo, foreground=texto)
    style.configure("TSeparator", background=borde)
    style.configure("TEntry", fieldbackground=panel, foreground=texto, insertcolor=texto,
                    bordercolor=borde_oscuro, relief="solid", borderwidth=2)
    style.configure("TButton", background=acento, foreground="white", borderwidth=2,
                    bordercolor=acento_oscuro, focusthickness=3, focuscolor=acento_suave, padding=(14, 8))
    style.map("TButton",
              background=[("disabled", borde_oscuro), ("pressed", acento_oscuro), ("active", acento_hover)],
              bordercolor=[("pressed", acento_oscuro), ("active", acento_oscuro)],
              foreground=[("disabled", texto_muted)])
    # Botón inicio: acento púrpura/indigo (estilo API)
    acento_inicio = getattr(root, "_acento_inicio", acento) if hasattr(root, "_acento_inicio") else acento
    acento_inicio_oscuro = "#4f46e5"
    acento_inicio_hover = "#818cf8"
    style.configure("Inicio.TButton", background=acento_inicio, foreground="white", borderwidth=2,
                    bordercolor=acento_inicio_oscuro, font=("Segoe UI", 11, "bold"), padding=(20, 12))
    style.map("Inicio.TButton",
              background=[("disabled", borde_oscuro), ("pressed", acento_inicio_oscuro), ("active", acento_inicio_hover)],
              bordercolor=[("pressed", acento_inicio_oscuro), ("active", acento_inicio_oscuro)])
    style.configure("Treeview", background=panel, foreground=texto, fieldbackground=panel,
                    bordercolor=borde, rowheight=24)
    heading_bg = "#334155" if fondo == COLOR_FONDO else "#cbd5e1"
    style.configure("Treeview.Heading", background=heading_bg, foreground=texto,
                    bordercolor=borde, relief="solid", borderwidth=1, font=("Segoe UI", 9, "bold"))
    style.configure("Vertical.TScrollbar", background=borde_oscuro, bordercolor=borde,
                    troughcolor=fondo, arrowcolor=texto)
    style.configure("TPanedwindow", background=fondo)


def aplicar_tema_moderno(root: tk.Misc) -> None:
    """Tema oscuro (azul/gris). Botón Inicio usa acento púrpura (estilo API)."""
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
    # Marcar uso de acento API para Inicio.TButton (púrpura)
    root._acento_inicio = ACENTO_INDIGO
    _aplicar_colores(root, fondo, panel, texto, texto_muted, borde, borde_oscuro,
                     acento, acento_oscuro, acento_hover, acento_suave)


def aplicar_tema_claro(root: tk.Misc) -> None:
    """Tema claro. Botón Inicio usa acento púrpura (estilo API)."""
    fondo = COLOR_FONDO_CLARO
    panel = COLOR_PANEL_CLARO
    texto = "#0f172a"
    texto_muted = "#475569"
    borde = "#94a3b8"
    borde_oscuro = "#64748b"
    acento = "#2563eb"
    acento_oscuro = "#1d4ed8"
    acento_hover = "#3b82f6"
    acento_suave = "#dbeafe"
    root._acento_inicio = ACENTO_INDIGO
    _aplicar_colores(root, fondo, panel, texto, texto_muted, borde, borde_oscuro,
                     acento, acento_oscuro, acento_hover, acento_suave)


def aplicar_tema_segun_preferencia(root: tk.Misc) -> str:
    """Aplica tema oscuro o claro según preferencias guardadas. Devuelve 'oscuro' o 'claro'."""
    try:
        from .preferencias import obtener_tema, TEMA_CLARO
        tema = obtener_tema()
        if tema == TEMA_CLARO:
            aplicar_tema_claro(root)
            return TEMA_CLARO
    except Exception:
        pass
    aplicar_tema_moderno(root)
    return "oscuro"
