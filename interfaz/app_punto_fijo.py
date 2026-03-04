"""Ventana Punto Fijo: x = g(x) = 0.5·cos(x) + 1.5 (crecimiento base de datos)."""
import time
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure
import numpy as np

from metodos import punto_fijo, verificar_convergencia, construir_cobweb
from funciones import g_punto_fijo, g_prime_punto_fijo
from utils import parse_float, parse_int, formato_numero
from .tema import aplicar_tema_moderno, animar_resultado, COLOR_PANEL
from .exportar import exportar_treeview_a_csv
from .preferencias import bienvenida_ya_mostrada, marcar_bienvenida_mostrada


class AppPuntoFijo(ttk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        if isinstance(parent, (tk.Tk, tk.Toplevel)):
            aplicar_tema_moderno(parent)
            parent.title("Punto Fijo - Crecimiento de Base de Datos (x = 0.5·cos(x) + 1.5)")
            parent.geometry("1280x820")
            parent.minsize(900, 650)
        self.tol = 1e-8
        self.max_iter = 500
        self.limite_div = 1e6
        self.iteraciones = []
        self.raiz = None
        self.mensaje = ""
        self.valores_iniciales = [0.5, 1.0, 1.5, 2.0]
        self.resultados_multiples = []
        self._crear_widgets()
        self.after(100, self._mostrar_bienvenida)

    def _mostrar_bienvenida(self):
        if not bienvenida_ya_mostrada("punto_fijo"):
            messagebox.showinfo(
                "Punto Fijo",
                "Método de punto fijo para x = g(x) = 0.5·cos(x) + 1.5.\n\n"
                "Elige x₀, tolerancia y máx. iter. Puedes comparar varios x₀.",
            )
            marcar_bienvenida_mostrada("punto_fijo")

    def _crear_widgets(self):
        frame_entrada = ttk.LabelFrame(self, text="Panel de entrada", padding=10)
        frame_entrada.pack(fill=tk.X, padx=10, pady=5)
        fila1 = ttk.Frame(frame_entrada)
        fila1.pack(fill=tk.X)
        ttk.Label(fila1, text="Función: x = g(x) = 0.5·cos(x) + 1.5").pack(side=tk.LEFT, padx=(0, 20))
        ttk.Label(fila1, text="x₀:").pack(side=tk.LEFT, padx=(10, 2))
        self.entry_x0 = ttk.Entry(fila1, width=8)
        self.entry_x0.insert(0, "1.0")
        self.entry_x0.pack(side=tk.LEFT, padx=2)
        ttk.Label(fila1, text="Tolerancia:").pack(side=tk.LEFT, padx=(10, 2))
        self.entry_tol = ttk.Entry(fila1, width=10)
        self.entry_tol.insert(0, "1e-8")
        self.entry_tol.pack(side=tk.LEFT, padx=2)
        ttk.Label(fila1, text="Máx. iter:").pack(side=tk.LEFT, padx=(10, 2))
        self.entry_max_iter = ttk.Entry(fila1, width=6)
        self.entry_max_iter.insert(0, "500")
        self.entry_max_iter.pack(side=tk.LEFT, padx=2)
        fila2 = ttk.Frame(frame_entrada)
        fila2.pack(fill=tk.X, pady=(8, 0))
        self.x0_var = tk.StringVar(value="1.0")
        for x0 in self.valores_iniciales:
            ttk.Radiobutton(fila2, text=str(x0), variable=self.x0_var, value=str(x0)).pack(side=tk.LEFT, padx=4)
        ttk.Button(fila2, text="Calcular", command=self.calcular).pack(side=tk.LEFT, padx=15)
        ttk.Button(fila2, text="Limpiar", command=self.limpiar).pack(side=tk.LEFT, padx=5)
        ttk.Button(fila2, text="Exportar CSV", command=lambda: exportar_treeview_a_csv(self.tree, "punto_fijo_iteraciones")).pack(side=tk.LEFT, padx=5)
        ttk.Button(fila2, text="Comparar todos x₀", command=self.comparar_todos).pack(side=tk.LEFT, padx=5)

        paned = ttk.PanedWindow(self, orient=tk.VERTICAL)
        paned.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self.frame_tabla = ttk.LabelFrame(paned, text="Tabla: n, x_n, g(x_n), Error abs., Error rel. (%)", padding=5)
        paned.add(self.frame_tabla, weight=1)
        columnas = ("n", "x_n", "g(x_n)", "Error abs.", "Error rel. (%)")
        self.tree = ttk.Treeview(self.frame_tabla, columns=columnas, show="headings", height=8)
        for col in columnas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        scroll_tabla = ttk.Scrollbar(self.frame_tabla, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll_tabla.set)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scroll_tabla.pack(side=tk.RIGHT, fill=tk.Y)

        frame_graficas = ttk.Frame(paned)
        paned.add(frame_graficas, weight=2)
        fig = Figure(figsize=(12, 5.5), dpi=100)
        self.ax1 = fig.add_subplot(121)
        self.ax2 = fig.add_subplot(122)
        fig.tight_layout(pad=2.0)
        self.canvas = FigureCanvasTkAgg(fig, master=frame_graficas)
        toolbar = NavigationToolbar2Tk(self.canvas, frame_graficas)
        toolbar.update()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        frame_res = ttk.LabelFrame(self, text="Resultados finales", padding=10)
        frame_res.pack(fill=tk.X, padx=10, pady=5)
        self.txt_resultado = scrolledtext.ScrolledText(frame_res, height=6, wrap=tk.WORD, font=("Consolas", 9))
        self.txt_resultado.pack(fill=tk.X)

    def _get_params(self):
        try:
            sx = (self.entry_x0.get() or self.x0_var.get()).strip().replace(",", ".")
            x0 = parse_float(sx, 1.0)
            tol = parse_float(self.entry_tol.get(), 1e-8)
            max_iter = parse_int(self.entry_max_iter.get(), 500)
            return x0, tol, max_iter
        except Exception:
            messagebox.showerror("Valores inválidos", "Revise x₀, tolerancia y máx. iter.")
            return 1.0, 1e-8, 500

    def limpiar(self):
        self.entry_x0.delete(0, tk.END)
        self.entry_x0.insert(0, "1.0")
        self.x0_var.set("1.0")
        self.entry_tol.delete(0, tk.END)
        self.entry_tol.insert(0, "1e-8")
        self.entry_max_iter.delete(0, tk.END)
        self.entry_max_iter.insert(0, "500")
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.ax1.clear()
        self.ax2.clear()
        self.txt_resultado.delete(1.0, tk.END)
        self.txt_resultado.insert(tk.END, "Valores reseteados. Ingrese parámetros y pulse Calcular.")
        self.canvas.draw()

    def _llenar_tabla(self, iteraciones):
        for item in self.tree.get_children():
            self.tree.delete(item)
        if not iteraciones and getattr(self, "mensaje", None):
            msg = self.mensaje[:70] + "…" if len(self.mensaje) > 70 else self.mensaje
            self.tree.insert("", tk.END, values=("—", "—", "—", "—", msg))
            return
        for it in iteraciones:
            err_rel_pct = (it["error_rel"] * 100) if it.get("error_rel") is not None else None
            self.tree.insert("", tk.END, values=(
                it["n"], f"{it['x_n']:.8f}", f"{it['g_x_n']:.8f}",
                formato_numero(it.get("|x_n - g(x_n)|")),
                formato_numero(err_rel_pct) if err_rel_pct is not None else "—",
            ))

    def calcular(self):
        x0, self.tol, self.max_iter = self._get_params()
        t0 = time.perf_counter()
        self.iteraciones, self.raiz, self.mensaje = punto_fijo(
            x0, g_punto_fijo, self.tol, self.max_iter, self.limite_div, g_prime_punto_fijo
        )
        self.tiempo_ejec = time.perf_counter() - t0
        self._llenar_tabla(self.iteraciones)
        self._graficar_cobweb(x0)
        self._graficar_convergencia()
        self._actualizar_resultado(x0)

    def comparar_todos(self):
        _, self.tol, self.max_iter = self._get_params()
        self.resultados_multiples = []
        t0 = time.perf_counter()
        for x0 in self.valores_iniciales:
            iters, raiz, msg = punto_fijo(x0, g_punto_fijo, self.tol, self.max_iter, self.limite_div, g_prime_punto_fijo)
            self.resultados_multiples.append({"x0": x0, "iteraciones": iters, "raiz": raiz, "mensaje": msg})
        self.tiempo_ejec = time.perf_counter() - t0
        idx = self.valores_iniciales.index(1.0) if 1.0 in self.valores_iniciales else 0
        self._llenar_tabla(self.resultados_multiples[idx]["iteraciones"])
        self._graficar_cobweb_comparar()
        self._graficar_convergencia_comparar()
        self._actualizar_resultado_comparar()

    def _graficar_cobweb(self, x0):
        self.ax1.clear()
        x_plot = np.linspace(0.2, 2.2, 300)
        y_g = np.array([g_punto_fijo(xi) for xi in x_plot])
        self.ax1.plot(x_plot, x_plot, "k-", lw=1.5, label="y = x")
        self.ax1.plot(x_plot, y_g, "b-", lw=2, label="y = g(x)")
        xs_lineas, ys_lineas = construir_cobweb(self.iteraciones)
        for xl, yl in zip(xs_lineas, ys_lineas):
            self.ax1.plot(xl, yl, "r-", alpha=0.7, lw=1)
        if self.iteraciones:
            xn_pts = [it["x_n"] for it in self.iteraciones]
            gxn_pts = [it["g_x_n"] for it in self.iteraciones]
            self.ax1.scatter(xn_pts, xn_pts, c="orange", s=25, zorder=5, label="(x_n, x_n)")
            self.ax1.scatter(xn_pts, gxn_pts, c="green", s=25, zorder=5, label="(x_n, g(x_n))")
        self.ax1.set_xlabel("x")
        self.ax1.set_ylabel("y")
        self.ax1.set_title(f"Diagrama de telaraña (cobweb) — x₀ = {x0}")
        self.ax1.legend(loc="best", fontsize=7)
        self.ax1.grid(True, alpha=0.3)
        self.ax1.set_xlim(0.2, 2.2)
        self.ax1.set_ylim(0.2, 2.2)
        self.ax1.set_aspect("equal")

    def _graficar_convergencia(self):
        self.ax2.clear()
        if len(self.iteraciones) < 2:
            self.ax2.set_title("Convergencia (se necesitan al menos 2 iteraciones)")
            return
        ns = [it["n"] for it in self.iteraciones]
        difs = [it["|x_n - g(x_n)|"] for it in self.iteraciones]
        errs = [it["error_rel"] for it in self.iteraciones if it.get("error_rel") is not None]
        ns_err = [it["n"] for it in self.iteraciones if it.get("error_rel") is not None]
        self.ax2.semilogy(ns, difs, "o-", label="|x_n - g(x_n)|", color="C0")
        if ns_err:
            self.ax2.semilogy(ns_err, errs, "s-", label="Error relativo", color="C1")
        self.ax2.axhline(self.tol, color="gray", ls="--", alpha=0.7, label=f"Tolerancia {self.tol:.0e}")
        self.ax2.set_xlabel("Iteración n")
        self.ax2.set_ylabel("Error")
        self.ax2.set_title("Convergencia del error")
        self.ax2.legend(loc="best", fontsize=8)
        self.ax2.grid(True, alpha=0.3)

    def _actualizar_resultado(self, x0):
        self.txt_resultado.delete(1.0, tk.END)
        _, _, msg_conv = verificar_convergencia(g_prime_punto_fijo, 0.0, 3.0)
        self.txt_resultado.insert(tk.END, f"Verificación |g'(x)|<1: {msg_conv}\n\n")
        if self.raiz is not None:
            self.txt_resultado.insert(tk.END, f"Raíz aproximada: {self.raiz:.8f}\n")
            self.txt_resultado.insert(tk.END, f"Número de iteraciones: {len(self.iteraciones)}\n")
            err_final = self.iteraciones[-1].get("|x_n - g(x_n)|")
            self.txt_resultado.insert(tk.END, f"Error final: {formato_numero(err_final)}\n")
        else:
            self.txt_resultado.insert(tk.END, "Raíz: no encontrada.\n")
        if hasattr(self, "tiempo_ejec"):
            self.txt_resultado.insert(tk.END, f"Tiempo: {self.tiempo_ejec*1000:.4f} ms\n")
        self.txt_resultado.insert(tk.END, f"Mensaje: {self.mensaje}\n")
        self.canvas.draw()
        self.after(50, lambda: animar_resultado(self.txt_resultado, COLOR_PANEL))

    def _graficar_cobweb_comparar(self):
        self.ax1.clear()
        x_plot = np.linspace(0.2, 2.2, 300)
        y_g = np.array([g_punto_fijo(xi) for xi in x_plot])
        self.ax1.plot(x_plot, x_plot, "k-", lw=1.5, label="y = x")
        self.ax1.plot(x_plot, y_g, "b-", lw=2, label="y = g(x)")
        colores = ["C0", "C1", "C2", "C3"]
        for k, res in enumerate(self.resultados_multiples):
            iters = res["iteraciones"]
            if not iters:
                continue
            xs_lineas, ys_lineas = construir_cobweb(iters)
            c = colores[k % len(colores)]
            for xl, yl in zip(xs_lineas, ys_lineas):
                self.ax1.plot(xl, yl, color=c, alpha=0.5, lw=1)
            xns = [it["x_n"] for it in iters]
            gxns = [it["g_x_n"] for it in iters]
            self.ax1.scatter(xns, xns, c=c, s=15, zorder=5)
            self.ax1.scatter(xns, gxns, c=c, s=15, zorder=5, marker="s")
        self.ax1.set_xlabel("x")
        self.ax1.set_ylabel("y")
        self.ax1.set_title("Cobweb para distintos x₀ (0.5, 1.0, 1.5, 2.0)")
        from matplotlib.lines import Line2D
        legend_elements = [
            Line2D([0], [0], color="k", lw=2, label="y = x"),
            Line2D([0], [0], color="b", lw=2, label="y = g(x)"),
        ]
        for k, x0 in enumerate(self.valores_iniciales):
            legend_elements.append(Line2D([0], [0], color=colores[k], lw=2, label=f"x₀ = {x0}"))
        self.ax1.legend(handles=legend_elements, loc="best", fontsize=7)
        self.ax1.grid(True, alpha=0.3)
        self.ax1.set_xlim(0.2, 2.2)
        self.ax1.set_ylim(0.2, 2.2)
        self.ax1.set_aspect("equal")

    def _graficar_convergencia_comparar(self):
        self.ax2.clear()
        colores = ["C0", "C1", "C2", "C3"]
        for k, res in enumerate(self.resultados_multiples):
            iters = res["iteraciones"]
            if len(iters) < 2:
                continue
            ns = [it["n"] for it in iters]
            difs = [it["|x_n - g(x_n)|"] for it in iters]
            self.ax2.semilogy(ns, difs, "o-", color=colores[k], label=f"x₀ = {res['x0']}")
        self.ax2.axhline(self.tol, color="gray", ls="--", alpha=0.7, label=f"Tol. {self.tol:.0e}")
        self.ax2.set_xlabel("Iteración n")
        self.ax2.set_ylabel("|x_n - g(x_n)|")
        self.ax2.set_title("Comparación de convergencia según x₀")
        self.ax2.legend(loc="best", fontsize=8)
        self.ax2.grid(True, alpha=0.3)

    def _actualizar_resultado_comparar(self):
        self.txt_resultado.delete(1.0, tk.END)
        _, _, msg_conv = verificar_convergencia(g_prime_punto_fijo, 0.0, 3.0)
        self.txt_resultado.insert(tk.END, f"Verificación: {msg_conv}\n\n=== COMPARACIÓN POR x₀ ===\n\n")
        for res in self.resultados_multiples:
            x0, n_iter, raiz = res["x0"], len(res["iteraciones"]), res["raiz"]
            if raiz is not None:
                self.txt_resultado.insert(tk.END, f"x₀ = {x0}:  raíz ≈ {raiz:.10f}  |  iteraciones = {n_iter}\n")
            else:
                self.txt_resultado.insert(tk.END, f"x₀ = {x0}:  {res['mensaje']}  (n = {n_iter})\n")
        if hasattr(self, "tiempo_ejec"):
            self.txt_resultado.insert(tk.END, f"\nTiempo total: {self.tiempo_ejec*1000:.4f} ms\n")
        self.canvas.draw()
        self.after(50, lambda: animar_resultado(self.txt_resultado, COLOR_PANEL))


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Punto Fijo - Crecimiento de Base de Datos")
    root.geometry("1280x820")
    root.minsize(900, 650)
    aplicar_tema_moderno(root)
    AppPuntoFijo(root).pack(fill=tk.BOTH, expand=True)
    root.mainloop()
