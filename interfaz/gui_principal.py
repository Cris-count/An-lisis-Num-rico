"""
Ventana principal: inicio informativo (sin login), menú de métodos en pestañas.
Incluye: Acerca de, tema claro/oscuro, tooltips, atajos, icono y métodos embebidos en pestañas.
"""
import tkinter as tk
from tkinter import ttk, messagebox

import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np

from .app_biseccion import AppBiseccion
from .app_falsa_posicion import AppFalsaPosicion
from .app_punto_fijo import AppPuntoFijo
from .app_newton import AppNewtonRaphson
from .app_secante import AppSecante
from .tema import aplicar_tema_moderno, aplicar_tema_claro, aplicar_tema_segun_preferencia, animar_entrada_frame
from .imagen_inicio import generar_icono_ventana
from .preferencias import guardar_tema, obtener_tema, TEMA_OSCURO, TEMA_CLARO

VERSION = "1.0"
NOMBRE_APP = "Métodos Numéricos — Raíces de ecuaciones"


def _crear_tooltip(widget, texto):
    """Crea un tooltip que se muestra al pasar el ratón sobre el widget."""
    tip = [None]
    def on_enter(e):
        x = widget.winfo_rootx() + 20
        y = widget.winfo_rooty() + widget.winfo_height() + 2
        tip[0] = tw = tk.Toplevel(widget)
        tw.wm_overrideredirect(True)
        tw.wm_geometry(f"+{x}+{y}")
        lbl = tk.Label(tw, text=texto, justify=tk.LEFT, background="#1e293b", foreground="#f1f5f9",
                       relief=tk.SOLID, borderwidth=1, font=("Segoe UI", 9), padx=6, pady=4)
        lbl.pack()
    def on_leave(e):
        if tip[0]:
            tip[0].destroy()
            tip[0] = None
    widget.bind("<Enter>", on_enter)
    widget.bind("<Leave>", on_leave)


def _animar_entrada_escalonada(root, widgets_con_delay):
    """Muestra una lista de (widget, delay_ms) con pack; efecto de entrada animada."""
    for i, (w, delay_ms) in enumerate(widgets_con_delay):
        def _do(delay, widget):
            def _pack():
                try:
                    pady = getattr(widget, "_anim_pady", (4, 4))
                    fill = getattr(widget, "_anim_fill", tk.NONE)
                    expand = getattr(widget, "_anim_expand", False)
                    widget.pack(pady=pady, fill=fill, expand=expand)
                except (tk.TclError, AttributeError):
                    pass
            root.after(delay, _pack)
        _do(delay_ms, w)


def _crear_pantalla_inicio(root, notebook, ir_a_metodos, tema_actual_cb, cambiar_tema_cb):
    """Pantalla de inicio reorganizada para primera impresión: hero, CTA destacado, valor (métodos), ejemplo y pie."""
    frame = ttk.Frame(notebook, padding=20)
    is_claro = (tema_actual_cb() == TEMA_CLARO)

    if is_claro:
        color_titulo_sec = "#334155"
        color_desc = "#475569"
        color_acerca = "#64748b"
        graph_face = "#e2e8f0"
        graph_ejes = "#475569"
        canvas_bg = "#e2e8f0"
        panel_bg = "#f1f5f9"
        sombra = "#cbd5e1"
        borde_3d = "#94a3b8"
    else:
        color_titulo_sec = "#94a3b8"
        color_desc = "#94a3b8"
        color_acerca = "#94a3b8"
        graph_face = "#0f172a"
        graph_ejes = "#94a3b8"
        canvas_bg = "#0f172a"
        panel_bg = "#1e293b"
        sombra = "#020617"
        borde_3d = "#475569"

    # Primera impresión: hero, CTA, valor, luego detalles
    contenedor = ttk.Frame(frame, padding=0)
    contenedor.pack(fill=tk.BOTH, expand=True)

    # 1. Hero: nombre + tagline
    lbl_titulo = ttk.Label(contenedor, text="Métodos Numéricos", font=("Segoe UI", 26, "bold"))
    lbl_titulo._anim_pady = (16, 4)
    try:
        lbl_titulo.configure(foreground=color_titulo_sec if is_claro else "#f1f5f9")
    except tk.TclError:
        pass
    lbl_tagline = ttk.Label(contenedor, text="Resuelve ecuaciones no lineales de forma interactiva", font=("Segoe UI", 11))
    lbl_tagline._anim_pady = (0, 20)
    try:
        lbl_tagline.configure(foreground=color_desc)
    except tk.TclError:
        pass

    # 2. Acción principal
    btn_entrar = ttk.Button(contenedor, text="  Comenzar  ", command=ir_a_metodos, style="Inicio.TButton")
    btn_entrar._anim_pady = (0, 12)
    def _on_enter(e):
        btn_entrar.state(("active",))
        root.configure(cursor="hand2")
    def _on_leave(e):
        btn_entrar.state(("!active",))
        root.configure(cursor="")
    btn_entrar.bind("<Enter>", _on_enter)
    btn_entrar.bind("<Leave>", _on_leave)

    # 3. Mensaje de confianza
    lbl_acceso = ttk.Label(contenedor, text="Sin registro · Acceso directo", font=("Segoe UI", 9))
    lbl_acceso._anim_pady = (0, 24)
    try:
        lbl_acceso.configure(foreground=color_desc)
    except tk.TclError:
        pass

    # 4. Qué incluye
    lbl_incluye = ttk.Label(contenedor, text="Incluye:", font=("Segoe UI", 10, "bold"))
    lbl_incluye._anim_pady = (0, 4)
    try:
        lbl_incluye.configure(foreground=color_titulo_sec)
    except tk.TclError:
        pass
    metodos_texto = "Bisección · Falsa Posición · Punto Fijo · Newton-Raphson · Secante"
    lbl_metodos = ttk.Label(contenedor, text=metodos_texto, font=("Segoe UI", 9), justify=tk.CENTER)
    lbl_metodos._anim_pady = (0, 16)
    try:
        lbl_metodos.configure(foreground=color_desc)
    except tk.TclError:
        pass
    frame._lbl_desc = lbl_metodos

    # 5. Ejemplo (secundario)
    lbl_titulo_grafica = ttk.Label(contenedor, text="Ejemplo: búsqueda de raíz", font=("Segoe UI", 10, "bold"))
    lbl_titulo_grafica._anim_pady = (4, 4)
    try:
        lbl_titulo_grafica.configure(foreground=color_titulo_sec)
    except tk.TclError:
        pass

    # Gráfica
    frame_grafica = ttk.Frame(contenedor, padding=0)
    frame_grafica._anim_pady = (0, 12)
    frame_grafica._anim_fill = tk.BOTH
    frame_grafica._anim_expand = True
    try:
        fig = Figure(figsize=(4, 1.8), dpi=80, facecolor=graph_face)
        ax = fig.add_subplot(111, facecolor=graph_face)
        x = np.linspace(-0.5, 2.5, 200)
        ax.plot(x, x**2 - 2, "#6366f1", lw=2, label="f(x) = x² − 2")
        ax.axhline(0, color="gray", ls="--", alpha=0.7)
        ax.axvline(np.sqrt(2), color="#ec4899", ls=":", alpha=0.9, label="raíz ≈ √2")
        ax.set_xlabel("x", color=graph_ejes, fontsize=8)
        ax.set_ylabel("f(x)", color=graph_ejes, fontsize=8)
        ax.tick_params(colors=graph_ejes, labelsize=7)
        ax.legend(loc="upper right", fontsize=6)
        for spine in ax.spines.values():
            spine.set_color(graph_ejes)
        fig.tight_layout(pad=0.8)
        canvas_fig = FigureCanvasTkAgg(fig, master=frame_grafica)
        canvas_fig.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        frame._grafica = canvas_fig
        frame._lbl_titulo_grafica = lbl_titulo_grafica
    except Exception:
        pass

    # 6. Pie: tema y acerca (discreto)
    pie = ttk.Frame(contenedor, padding=0)
    pie._anim_pady = (12, 0)
    f_tema = ttk.Frame(pie, padding=0)
    f_tema.pack(side=tk.LEFT)
    ttk.Label(f_tema, text="Tema:", font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=(0, 6))
    var_tema = tk.StringVar(value=tema_actual_cb())
    ttk.Radiobutton(f_tema, text="Oscuro", variable=var_tema, value=TEMA_OSCURO, command=lambda: cambiar_tema_cb(TEMA_OSCURO)).pack(side=tk.LEFT, padx=2)
    ttk.Radiobutton(f_tema, text="Claro", variable=var_tema, value=TEMA_CLARO, command=lambda: cambiar_tema_cb(TEMA_CLARO)).pack(side=tk.LEFT, padx=2)
    ttk.Label(pie, text="  ·  ", font=("Segoe UI", 9)).pack(side=tk.LEFT)
    lbl_acerca = ttk.Label(pie, text="Acerca de", font=("Segoe UI", 9, "bold"))
    lbl_acerca.pack(side=tk.LEFT, padx=2)
    try:
        lbl_acerca.configure(foreground=color_acerca)
    except tk.TclError:
        pass
    btn_acerca = ttk.Button(pie, text="Ver información", command=lambda: messagebox.showinfo("Acerca de", f"{NOMBRE_APP}\nVersión {VERSION}\n\nProyecto Análisis Numérico.\nRaíces de ecuaciones no lineales."))
    btn_acerca.pack(side=tk.LEFT, padx=2)

    frame._lbl_acceso = lbl_acceso
    frame._lbl_acerca = lbl_acerca

    # Orden de aparición: primero lo que impacta (hero, CTA), luego detalles
    secuencia = [
        (lbl_titulo, 50),
        (lbl_tagline, 130),
        (btn_entrar, 210),
        (lbl_acceso, 300),
        (lbl_incluye, 380),
        (lbl_metodos, 460),
        (lbl_titulo_grafica, 540),
        (frame_grafica, 620),
        (pie, 720),
    ]
    root.after(50, lambda: _animar_entrada_escalonada(root, secuencia))

    def actualizar_colores_inicio(es_claro):
        c_sec = "#334155" if es_claro else "#94a3b8"
        c_desc = "#475569" if es_claro else "#94a3b8"
        c_acerca = "#64748b" if es_claro else "#94a3b8"
        for lbl, c in [(getattr(frame, "_lbl_titulo_grafica", None), c_sec),
                       (getattr(frame, "_lbl_desc", None), c_desc),
                       (getattr(frame, "_lbl_acceso", None), c_desc),
                       (getattr(frame, "_lbl_acerca", None), c_acerca),
                       (lbl_titulo, c_sec if es_claro else "#f1f5f9"),
                       (lbl_tagline, c_desc),
                       (lbl_incluye, c_sec)]:
            if lbl is not None:
                try:
                    lbl.configure(foreground=c)
                except (tk.TclError, AttributeError):
                    pass
    frame.actualizar_colores_inicio = actualizar_colores_inicio

    return frame


def _crear_pantalla_metodos(root, notebook, ir_a_inicio, abrir_metodo):
    """Menú de métodos con tooltips y botón Volver al inicio."""
    frame = ttk.Frame(notebook, padding=25)

    btn_volver = ttk.Button(frame, text="← Volver al inicio", command=ir_a_inicio)
    btn_volver.pack(fill=tk.X, pady=(0, 20))
    _crear_tooltip(btn_volver, "Vuelve a la pantalla de bienvenida (también Escape)")

    ttk.Label(frame, text="Seleccione un método numérico:", font=("Segoe UI", 12, "bold")).pack(pady=(0, 20))

    metodos = [
        ("Bisección (factor de carga óptimo en caché)", "Calcula el λ óptimo en búsqueda en caché. f(λ)=T'(λ)=0.", lambda: abrir_metodo("Bisección", AppBiseccion)),
        ("Bisección y Falsa Posición (polinomio)", "Compara ambos métodos sobre f(x)=x³-6x²+11x-6.5.", lambda: abrir_metodo("Bisección y Falsa Posición", AppFalsaPosicion)),
        ("Punto Fijo (crecimiento base de datos)", "x=g(x)=0.5·cos(x)+1.5. Diagrama de telaraña.", lambda: abrir_metodo("Punto Fijo", AppPuntoFijo)),
        ("Newton-Raphson (concurrencia)", "T(n)=n³-8n²+20n-16=0. Incluye comparación con Secante.", lambda: abrir_metodo("Newton-Raphson", AppNewtonRaphson)),
        ("Secante (escalabilidad)", "P(x)=x·e^(-x/2)-0.3=0. Incluye comparación con Newton.", lambda: abrir_metodo("Secante", AppSecante)),
    ]
    for texto, tooltip_text, cmd in metodos:
        btn = ttk.Button(frame, text=texto, command=cmd)
        btn.pack(fill=tk.X, pady=6)
        _crear_tooltip(btn, tooltip_text)
        btn.bind("<Enter>", lambda e, b=btn: b.state(("active",)))
        btn.bind("<Leave>", lambda e, b=btn: b.state(("!active",)))

    ttk.Separator(frame, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=15)
    ttk.Label(frame, text="Cada método se abre en el área de contenido al pulsar su botón.", font=("Segoe UI", 9), foreground="gray").pack()

    return frame


def main_gui():
    root = tk.Tk()
    root.title(NOMBRE_APP)
    root.geometry("560x660")
    root.minsize(500, 580)

    tema_actual = aplicar_tema_segun_preferencia(root)

    try:
        path_ico = generar_icono_ventana()
        root.iconbitmap(path_ico)
    except Exception:
        pass

    # Contenedor principal: barra de botones + área de contenido
    main_container = ttk.Frame(root, padding=0)
    main_container.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

    # Barra de botones (sustituye las pestañas del Notebook)
    barra = ttk.Frame(main_container)
    barra.pack(fill=tk.X, pady=(0, 5))
    contenido = ttk.Frame(main_container, padding=0)
    contenido.pack(fill=tk.BOTH, expand=True)

    vista_actual = [None]  # referencia mutable para saber qué está visible

    def cambiar_tema(tema):
        nonlocal tema_actual
        if tema == TEMA_CLARO:
            aplicar_tema_claro(root)
        else:
            aplicar_tema_moderno(root)
        tema_actual = tema
        guardar_tema(tema)
        if hasattr(frame_inicio, "actualizar_colores_inicio"):
            frame_inicio.actualizar_colores_inicio(tema == TEMA_CLARO)

    def mostrar(vista):
        for w in contenido.winfo_children():
            w.pack_forget()
        vista.pack(fill=tk.BOTH, expand=True)
        vista_actual[0] = vista
        if vista == frame_inicio:
            btn_inicio.state(("pressed",))
            btn_metodos.state(("!pressed",))
            btn_volver_lista.pack_forget()
        elif vista == frame_metodos:
            btn_inicio.state(("!pressed",))
            btn_metodos.state(("pressed",))
            btn_volver_lista.pack_forget()
        else:
            btn_inicio.state(("!pressed",))
            btn_metodos.state(("!pressed",))
            btn_volver_lista.pack(side=tk.LEFT, padx=4)
        if vista == frame_inicio:
            root.after(80, lambda: animar_entrada_frame(contenido, "#0f172a"))

    def ir_a_inicio():
        mostrar(frame_inicio)

    def ir_a_metodos():
        mostrar(frame_metodos)

    def volver_a_lista():
        mostrar(frame_metodos)

    tabs_metodos = {}

    def abrir_metodo(nombre, clase_app):
        if nombre in tabs_metodos:
            mostrar(tabs_metodos[nombre])
            return
        contenedor = ttk.Frame(contenido, padding=0)
        tabs_metodos[nombre] = contenedor
        app = clase_app(contenedor)
        app.pack(fill=tk.BOTH, expand=True)
        mostrar(contenedor)

    # Botones en lugar de pestañas
    btn_inicio = ttk.Button(barra, text="  Inicio  ", command=ir_a_inicio)
    btn_inicio.pack(side=tk.LEFT, padx=2)
    btn_metodos = ttk.Button(barra, text="  Métodos  ", command=ir_a_metodos)
    btn_metodos.pack(side=tk.LEFT, padx=2)
    btn_volver_lista = ttk.Button(barra, text="  ← Volver a lista  ", command=volver_a_lista)

    frame_inicio = _crear_pantalla_inicio(root, contenido, ir_a_metodos, lambda: obtener_tema(), cambiar_tema)
    frame_metodos = _crear_pantalla_metodos(root, contenido, ir_a_inicio, abrir_metodo)

    # Mostrar Inicio al abrir y marcar botón activo
    mostrar(frame_inicio)

    root.bind("<Return>", lambda e: ir_a_metodos() if vista_actual[0] == frame_inicio else None)
    root.bind("<Escape>", lambda e: ir_a_inicio() if vista_actual[0] == frame_metodos else volver_a_lista() if vista_actual[0] not in (frame_inicio, frame_metodos) else None)

    root.mainloop()


if __name__ == "__main__":
    main_gui()
