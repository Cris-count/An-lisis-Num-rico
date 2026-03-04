"""Ventana Newton-Raphson: T(n) = n³ - 8n² + 20n - 16 = 0 (concurrencia)."""
import time
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure
import numpy as np
from matplotlib.lines import Line2D

from metodos import newton_raphson, secante, ecuacion_tangente
from funciones import f_newton_concurrencia, f_prime_newton_concurrencia
from utils import parse_float, parse_int, formato_numero
from .tema import aplicar_tema_moderno, animar_resultado, COLOR_PANEL
from .exportar import exportar_treeview_a_csv
from .preferencias import bienvenida_ya_mostrada, marcar_bienvenida_mostrada


class AppNewtonRaphson(ttk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        if isinstance(parent, (tk.Tk, tk.Toplevel)):
            aplicar_tema_moderno(parent)
            parent.title("Newton-Raphson - Concurrencia (T(n) = n³ - 8n² + 20n - 16 = 0)")
            parent.geometry("1280x860")
            parent.minsize(900, 650)
        self.tol = 1e-10
        self.max_iter = 100
        self.iteraciones = []
        self.raiz = None
        self.mensaje = ""
        self.valores_iniciales = [1.0, 2.0, 3.0, 5.0]
        self.resultados_multiples = []
        self.secante_iters = []
        self.secante_raiz = None
        self._crear_widgets()
        self.after(100, self._mostrar_bienvenida)

    def _mostrar_bienvenida(self):
        if not bienvenida_ya_mostrada("newton"):
            messagebox.showinfo(
                "Newton-Raphson",
                "Método de Newton-Raphson para T(n) = n³ - 8n² + 20n - 16 = 0.\n\n"
                "Elige n₀ y opciones. Puedes comparar con Secante.",
            )
            marcar_bienvenida_mostrada("newton")

    def _crear_widgets(self):
        frame_entrada = ttk.LabelFrame(self, text="Panel de entrada", padding=10)
        frame_entrada.pack(fill=tk.X, padx=10, pady=5)
        fila1 = ttk.Frame(frame_entrada)
        fila1.pack(fill=tk.X)
        ttk.Label(fila1, text="Función: T(n) = n³ - 8n² + 20n - 16 = 0").pack(side=tk.LEFT, padx=(0, 20))
        ttk.Label(fila1, text="n₀:").pack(side=tk.LEFT, padx=(10, 2))
        self.entry_x0 = ttk.Entry(fila1, width=8)
        self.entry_x0.insert(0, "3.0")
        self.entry_x0.pack(side=tk.LEFT, padx=2)
        ttk.Label(fila1, text="Tolerancia:").pack(side=tk.LEFT, padx=(10, 2))
        self.entry_tol = ttk.Entry(fila1, width=10)
        self.entry_tol.insert(0, "1e-10")
        self.entry_tol.pack(side=tk.LEFT, padx=2)
        ttk.Label(fila1, text="Máx. iter:").pack(side=tk.LEFT, padx=(10, 2))
        self.entry_max_iter = ttk.Entry(fila1, width=6)
        self.entry_max_iter.insert(0, "100")
        self.entry_max_iter.pack(side=tk.LEFT, padx=2)
        fila2 = ttk.Frame(frame_entrada)
        fila2.pack(fill=tk.X, pady=(8, 0))
        self.x0_var = tk.StringVar(value="3.0")
        for x0 in self.valores_iniciales:
            ttk.Radiobutton(fila2, text=str(x0), variable=self.x0_var, value=str(x0)).pack(side=tk.LEFT, padx=4)
        ttk.Button(fila2, text="Calcular", command=self.calcular).pack(side=tk.LEFT, padx=15)
        ttk.Button(fila2, text="Limpiar", command=self.limpiar).pack(side=tk.LEFT, padx=5)
        ttk.Button(fila2, text="Exportar CSV", command=lambda: exportar_treeview_a_csv(self.tree, "newton_iteraciones")).pack(side=tk.LEFT, padx=5)
        ttk.Button(fila2, text="Comparar todos n₀", command=self.comparar_todos).pack(side=tk.LEFT, padx=5)
        ttk.Button(fila2, text="Newton vs Secante", command=self.comparar_secante).pack(side=tk.LEFT, padx=5)

        paned = ttk.PanedWindow(self, orient=tk.VERTICAL)
        paned.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self.frame_tabla = ttk.LabelFrame(paned, text="Tabla Newton-Raphson", padding=5)
        paned.add(self.frame_tabla, weight=1)
        columnas = ("n", "x_n", "f(x_n)", "f'(x_n)", "Error abs.", "Error rel. (%)")
        self.tree = ttk.Treeview(self.frame_tabla, columns=columnas, show="headings", height=8)
        for col in columnas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=95)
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
            x0 = parse_float(sx, 3.0)
            tol = parse_float(self.entry_tol.get(), 1e-10)
            max_iter = parse_int(self.entry_max_iter.get(), 100)
            return x0, tol, max_iter
        except Exception:
            messagebox.showerror("Valores inválidos", "Revise n₀, tolerancia y máx. iter.")
            return 3.0, 1e-10, 100

    def limpiar(self):
        self.entry_x0.delete(0, tk.END)
        self.entry_x0.insert(0, "3.0")
        self.x0_var.set("3.0")
        self.entry_tol.delete(0, tk.END)
        self.entry_tol.insert(0, "1e-10")
        self.entry_max_iter.delete(0, tk.END)
        self.entry_max_iter.insert(0, "100")
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.ax1.clear()
        self.ax2.clear()
        self.txt_resultado.delete(1.0, tk.END)
        self.txt_resultado.insert(tk.END, "Valores reseteados. Ingrese parámetros y pulse Calcular.")
        self.canvas.draw()

    def _llenar_tabla(self, iteraciones, es_newton=True):
        for item in self.tree.get_children():
            self.tree.delete(item)
        if not iteraciones and getattr(self, "mensaje", None):
            msg = self.mensaje[:60] + "…" if len(self.mensaje) > 60 else self.mensaje
            self.tree.insert("", tk.END, values=("—", "—", "—", "—", "—", msg))
            return
        for it in iteraciones:
            err_rel_pct = (it.get("error_rel") * 100) if it.get("error_rel") is not None else None
            fpx = it.get("f'(x_n)")
            self.tree.insert("", tk.END, values=(
                it["n"], f"{it['x_n']:.8f}", formato_numero(it.get("f(x_n)")),
                formato_numero(fpx) if (es_newton and fpx is not None) else "—",
                formato_numero(it.get("error_abs")), formato_numero(err_rel_pct) if err_rel_pct is not None else "—",
            ))

    def calcular(self):
        x0, self.tol, self.max_iter = self._get_params()
        t0 = time.perf_counter()
        self.iteraciones, self.raiz, self.mensaje = newton_raphson(
            x0, f_newton_concurrencia, f_prime_newton_concurrencia, self.tol, self.max_iter
        )
        self.tiempo_ejec = time.perf_counter() - t0
        self._llenar_tabla(self.iteraciones, es_newton=True)
        self._graficar_funcion_tangentes(x0)
        self._graficar_error_log()
        self._actualizar_resultado()

    def comparar_todos(self):
        _, self.tol, self.max_iter = self._get_params()
        self.resultados_multiples = []
        t0 = time.perf_counter()
        for x0 in self.valores_iniciales:
            iters, raiz, msg = newton_raphson(x0, f_newton_concurrencia, f_prime_newton_concurrencia, self.tol, self.max_iter)
            self.resultados_multiples.append({"x0": x0, "iteraciones": iters, "raiz": raiz, "mensaje": msg})
        self.tiempo_ejec = time.perf_counter() - t0
        idx = self.valores_iniciales.index(3.0) if 3.0 in self.valores_iniciales else 0
        self._llenar_tabla(self.resultados_multiples[idx]["iteraciones"], es_newton=True)
        self._graficar_tangentes_comparar()
        self._graficar_convergencia_comparar()
        self._actualizar_resultado_comparar()

    def comparar_secante(self):
        x0, self.tol, self.max_iter = self._get_params()
        x1 = x0 + 0.5
        t0 = time.perf_counter()
        self.iteraciones, self.raiz, self.mensaje = newton_raphson(
            x0, f_newton_concurrencia, f_prime_newton_concurrencia, self.tol, self.max_iter
        )
        self.secante_iters, self.secante_raiz, msg_sec = secante(
            x0, x1, f_newton_concurrencia, self.tol, self.max_iter
        )
        self.tiempo_ejec = time.perf_counter() - t0
        self._llenar_tabla(self.iteraciones, es_newton=True)
        self._graficar_funcion_tangentes(x0)
        self._graficar_newton_vs_secante()
        self._actualizar_resultado_newton_vs_secante(msg_sec)

    def _graficar_funcion_tangentes(self, x0):
        self.ax1.clear()
        xs = [it["x_n"] for it in self.iteraciones] if self.iteraciones else [x0]
        x_lo = min(0.5, min(xs), x0) - 0.5
        x_hi = max(6.5, max(xs), x0) + 0.5
        x_plot = np.linspace(x_lo, x_hi, 400)
        y_f = np.array([f_newton_concurrencia(xi) for xi in x_plot])
        self.ax1.plot(x_plot, y_f, "b-", lw=2, label="f(n) = T(n)")
        self.ax1.axhline(0, color="gray", ls="--", alpha=0.7)
        for it in self.iteraciones:
            xn = it["x_n"]
            x_tan = np.linspace(max(x_lo, xn - 1.5), min(x_hi, xn + 1.5), 50)
            y_tan = ecuacion_tangente(xn, x_tan, f_newton_concurrencia, f_prime_newton_concurrencia)
            self.ax1.plot(x_tan, y_tan, "r-", alpha=0.6, lw=1)
            self.ax1.scatter([xn], [f_newton_concurrencia(xn)], c="red", s=30, zorder=5)
        if self.iteraciones:
            self.ax1.scatter([self.iteraciones[0]["x_n"]], [f_newton_concurrencia(self.iteraciones[0]["x_n"])], c="green", s=80, marker="o", label="n₀", zorder=6)
        if self.raiz is not None:
            self.ax1.axvline(self.raiz, color="green", ls=":", alpha=0.8, label=f"raíz ≈ {self.raiz:.6f}")
        self.ax1.set_xlabel("n (threads)")
        self.ax1.set_ylabel("T(n)")
        self.ax1.set_title(f"f(n) y tangentes (n₀ = {x0})")
        self.ax1.legend(loc="best", fontsize=7)
        self.ax1.grid(True, alpha=0.3)
        self.ax1.set_xlim(x_lo, x_hi)

    def _graficar_error_log(self):
        self.ax2.clear()
        if len(self.iteraciones) < 2:
            return
        ns = [it["n"] for it in self.iteraciones if it.get("error_abs") is not None]
        errs = [it["error_abs"] for it in self.iteraciones if it.get("error_abs") is not None]
        if ns:
            self.ax2.semilogy(ns, errs, "o-", color="C0", label="Error absoluto")
            self.ax2.axhline(self.tol, color="gray", ls="--", alpha=0.7, label=f"Tol. {self.tol:.0e}")
        self.ax2.set_xlabel("Iteración n")
        self.ax2.set_ylabel("Error (escala log)")
        self.ax2.set_title("Convergencia del error")
        self.ax2.legend(loc="best", fontsize=8)
        self.ax2.grid(True, alpha=0.3, which="both")

    def _actualizar_resultado(self):
        self.txt_resultado.delete(1.0, tk.END)
        self.txt_resultado.insert(tk.END, "T'(n) = 3n² - 16n + 20 (derivada analítica).\n\n")
        if self.raiz is not None:
            self.txt_resultado.insert(tk.END, f"Raíz aproximada: {self.raiz:.8f}\n")
            self.txt_resultado.insert(tk.END, f"Número de iteraciones: {len(self.iteraciones)}\n")
            self.txt_resultado.insert(tk.END, f"Error final: {formato_numero(self.iteraciones[-1].get('error_abs'))}\n")
        else:
            self.txt_resultado.insert(tk.END, "Raíz: no encontrada.\n")
        if hasattr(self, "tiempo_ejec"):
            self.txt_resultado.insert(tk.END, f"Tiempo: {self.tiempo_ejec*1000:.4f} ms\n")
        self.txt_resultado.insert(tk.END, f"Mensaje: {self.mensaje}\n")
        self.canvas.draw()
        self.after(50, lambda: animar_resultado(self.txt_resultado, COLOR_PANEL))

    def _graficar_tangentes_comparar(self):
        self.ax1.clear()
        x_plot = np.linspace(0.5, 6.5, 400)
        y_f = np.array([f_newton_concurrencia(xi) for xi in x_plot])
        self.ax1.plot(x_plot, y_f, "b-", lw=2, label="f(n)")
        self.ax1.axhline(0, color="gray", ls="--", alpha=0.7)
        colores = ["C0", "C1", "C2", "C3"]
        for k, res in enumerate(self.resultados_multiples):
            iters = res["iteraciones"]
            if not iters:
                continue
            c = colores[k % len(colores)]
            for it in iters:
                xn = it["x_n"]
                x_tan = np.linspace(max(0.5, xn - 1.2), min(6.5, xn + 1.2), 30)
                y_tan = ecuacion_tangente(xn, x_tan, f_newton_concurrencia, f_prime_newton_concurrencia)
                self.ax1.plot(x_tan, y_tan, color=c, alpha=0.4, lw=0.8)
            self.ax1.scatter([iters[0]["x_n"]], [f_newton_concurrencia(iters[0]["x_n"])], c=c, s=50, zorder=5)
            if res["raiz"] is not None:
                self.ax1.scatter([res["raiz"]], [0], c=c, s=30, marker="x", zorder=5)
        self.ax1.set_xlabel("n (threads)")
        self.ax1.set_ylabel("T(n)")
        self.ax1.set_title("f(n) y tangentes para n₀ = 1, 2, 3, 5")
        legend_elements = [Line2D([0], [0], color="b", lw=2, label="f(n)")]
        for k, x0 in enumerate(self.valores_iniciales):
            legend_elements.append(Line2D([0], [0], color=colores[k], lw=2, label=f"n₀ = {x0}"))
        self.ax1.legend(handles=legend_elements, loc="best", fontsize=7)
        self.ax1.grid(True, alpha=0.3)
        self.ax1.set_xlim(0.5, 6.5)

    def _graficar_convergencia_comparar(self):
        self.ax2.clear()
        colores = ["C0", "C1", "C2", "C3"]
        for k, res in enumerate(self.resultados_multiples):
            iters = res["iteraciones"]
            ns = [it["n"] for it in iters if it.get("error_abs") is not None]
            errs = [it["error_abs"] for it in iters if it.get("error_abs") is not None]
            if ns:
                self.ax2.semilogy(ns, errs, "o-", color=colores[k], label=f"n₀ = {res['x0']}")
        self.ax2.axhline(self.tol, color="gray", ls="--", alpha=0.7, label=f"Tol. {self.tol:.0e}")
        self.ax2.set_xlabel("Iteración n")
        self.ax2.set_ylabel("Error (escala log)")
        self.ax2.set_title("Comparación convergencia según n₀")
        self.ax2.legend(loc="best", fontsize=8)
        self.ax2.grid(True, alpha=0.3, which="both")

    def _actualizar_resultado_comparar(self):
        self.txt_resultado.delete(1.0, tk.END)
        self.txt_resultado.insert(tk.END, "T'(n) = 3n² - 16n + 20.\n\n=== COMPARACIÓN POR n₀ ===\n\n")
        for res in self.resultados_multiples:
            x0, n_iter, raiz = res["x0"], len(res["iteraciones"]), res["raiz"]
            if raiz is not None:
                self.txt_resultado.insert(tk.END, f"n₀ = {x0}:  raíz ≈ {raiz:.10f}  |  iteraciones = {n_iter}\n")
            else:
                self.txt_resultado.insert(tk.END, f"n₀ = {x0}:  {res['mensaje']}  (n = {n_iter})\n")
        mejor = min((r for r in self.resultados_multiples if r["raiz"] is not None), key=lambda r: len(r["iteraciones"]), default=None)
        if mejor:
            self.txt_resultado.insert(tk.END, f"\nMenos iteraciones: n₀ = {mejor['x0']} ({len(mejor['iteraciones'])} iter).\n")
        if hasattr(self, "tiempo_ejec"):
            self.txt_resultado.insert(tk.END, f"\nTiempo total: {self.tiempo_ejec*1000:.4f} ms\n")
        self.canvas.draw()
        self.after(50, lambda: animar_resultado(self.txt_resultado, COLOR_PANEL))

    def _graficar_newton_vs_secante(self):
        self.ax2.clear()
        if len(self.iteraciones) >= 2:
            ns_n = [it["n"] for it in self.iteraciones if it.get("error_abs") is not None]
            err_n = [it["error_abs"] for it in self.iteraciones if it.get("error_abs") is not None]
            self.ax2.semilogy(ns_n, err_n, "o-", label="Newton-Raphson", color="C0")
        if len(self.secante_iters) >= 2:
            ns_s = [it["n"] for it in self.secante_iters if it.get("error_abs") is not None]
            err_s = [it["error_abs"] for it in self.secante_iters if it.get("error_abs") is not None]
            if ns_s:
                self.ax2.semilogy(ns_s, err_s, "s-", label="Secante", color="C1")
        self.ax2.axhline(self.tol, color="gray", ls="--", alpha=0.7, label=f"Tol. {self.tol:.0e}")
        self.ax2.set_xlabel("Iteración n")
        self.ax2.set_ylabel("Error (escala log)")
        self.ax2.set_title("Newton-Raphson vs Secante")
        self.ax2.legend(loc="best", fontsize=8)
        self.ax2.grid(True, alpha=0.3, which="both")

    def _actualizar_resultado_newton_vs_secante(self, msg_sec):
        self.txt_resultado.delete(1.0, tk.END)
        self.txt_resultado.insert(tk.END, "T'(n) = 3n² - 16n + 20.\n\n")
        raiz_n = f"{self.raiz:.8f}" if self.raiz is not None else "—"
        raiz_s = f"{self.secante_raiz:.8f}" if self.secante_raiz is not None else "—"
        self.txt_resultado.insert(tk.END, f"Newton-Raphson: raíz ≈ {raiz_n}, iteraciones = {len(self.iteraciones)}.\n")
        self.txt_resultado.insert(tk.END, f"Secante: raíz ≈ {raiz_s}, iteraciones = {len(self.secante_iters)}.\n")
        if hasattr(self, "tiempo_ejec"):
            self.txt_resultado.insert(tk.END, f"Tiempo: {self.tiempo_ejec*1000:.4f} ms\n")
        self.txt_resultado.insert(tk.END, f"Mensaje Newton: {self.mensaje}\n")
        self.canvas.draw()
        self.after(50, lambda: animar_resultado(self.txt_resultado, COLOR_PANEL))


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Newton-Raphson - Concurrencia")
    root.geometry("1280x860")
    root.minsize(900, 650)
    aplicar_tema_moderno(root)
    AppNewtonRaphson(root).pack(fill=tk.BOTH, expand=True)
    root.mainloop()
