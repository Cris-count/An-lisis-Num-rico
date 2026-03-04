"""Ventana Método de la Secante: P(x) = x·e^(-x/2) - 0.3 = 0 (escalabilidad)."""
import time
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure
import numpy as np

from metodos import secante, recta_secante, newton_raphson
from funciones import f_secante_escalabilidad, f_prime_secante_escalabilidad
from utils import parse_float, parse_int, formato_numero
from .tema import aplicar_tema_moderno, animar_resultado, COLOR_PANEL
from .exportar import exportar_treeview_a_csv
from .preferencias import bienvenida_ya_mostrada, marcar_bienvenida_mostrada


class AppSecante(ttk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        if isinstance(parent, (tk.Tk, tk.Toplevel)):
            aplicar_tema_moderno(parent)
            parent.title("Método de la Secante - Escalabilidad (P(x) = x·e^(-x/2) - 0.3 = 0)")
            parent.geometry("1300x880")
            parent.minsize(950, 650)
        self.tol = 1e-9
        self.max_iter = 100
        self.iteraciones = []
        self.raiz = None
        self.mensaje = ""
        self.eval_count_secante = 0
        self.newton_iters = []
        self.newton_raiz = None
        self.eval_f_newton = 0
        self.eval_fp_newton = 0
        self.tiempo_secante = 0.0
        self.tiempo_newton = 0.0
        self._crear_widgets()
        self.after(100, self._mostrar_bienvenida)

    def _mostrar_bienvenida(self):
        if not bienvenida_ya_mostrada("secante"):
            messagebox.showinfo(
                "Método de la Secante",
                "P(x) = x·e^(-x/2) - 0.3 = 0 (escalabilidad).\n\n"
                "Ingresa x₀, x₁ y parámetros. Puedes comparar con Newton-Raphson.",
            )
            marcar_bienvenida_mostrada("secante")

    def _crear_widgets(self):
        frame_entrada = ttk.LabelFrame(self, text="Panel de entrada", padding=10)
        frame_entrada.pack(fill=tk.X, padx=10, pady=5)
        fila1 = ttk.Frame(frame_entrada)
        fila1.pack(fill=tk.X)
        ttk.Label(fila1, text="Función: P(x) = x·e^(-x/2) - 0.3 = 0").pack(side=tk.LEFT, padx=(0, 20))
        ttk.Label(fila1, text="x₀:").pack(side=tk.LEFT, padx=(10, 2))
        self.x0_var = tk.StringVar(value="0.5")
        self.entry_x0 = ttk.Entry(fila1, textvariable=self.x0_var, width=8)
        self.entry_x0.pack(side=tk.LEFT, padx=2)
        ttk.Label(fila1, text="x₁:").pack(side=tk.LEFT, padx=(8, 2))
        self.x1_var = tk.StringVar(value="1.0")
        self.entry_x1 = ttk.Entry(fila1, textvariable=self.x1_var, width=8)
        self.entry_x1.pack(side=tk.LEFT, padx=2)
        ttk.Label(fila1, text="Tolerancia:").pack(side=tk.LEFT, padx=(10, 2))
        self.entry_tol = ttk.Entry(fila1, width=10)
        self.entry_tol.insert(0, "1e-9")
        self.entry_tol.pack(side=tk.LEFT, padx=2)
        ttk.Label(fila1, text="Máx. iter:").pack(side=tk.LEFT, padx=(10, 2))
        self.entry_max_iter = ttk.Entry(fila1, width=6)
        self.entry_max_iter.insert(0, "100")
        self.entry_max_iter.pack(side=tk.LEFT, padx=2)
        fila2 = ttk.Frame(frame_entrada)
        fila2.pack(fill=tk.X, pady=(8, 0))
        ttk.Button(fila2, text="Calcular", command=self.calcular_secante).pack(side=tk.LEFT, padx=15)
        ttk.Button(fila2, text="Limpiar", command=self.limpiar).pack(side=tk.LEFT, padx=5)
        ttk.Button(fila2, text="Exportar CSV", command=lambda: exportar_treeview_a_csv(self.tree, "secante_iteraciones")).pack(side=tk.LEFT, padx=5)
        ttk.Button(fila2, text="Secante vs Newton", command=self.comparar_newton).pack(side=tk.LEFT, padx=5)

        paned = ttk.PanedWindow(self, orient=tk.VERTICAL)
        paned.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self.frame_tabla = ttk.LabelFrame(paned, text="Tabla: n, x_{n-1}, x_n, f(x_n), x_{n+1}, Error abs., Error rel. (%)", padding=5)
        paned.add(self.frame_tabla, weight=1)
        columnas = ("n", "x_{n-1}", "x_n", "f(x_n)", "x_{n+1}", "Error abs.", "Error rel. (%)")
        self.tree = ttk.Treeview(self.frame_tabla, columns=columnas, show="headings", height=8)
        for col in columnas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=88)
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
        self.txt_resultado = scrolledtext.ScrolledText(frame_res, height=8, wrap=tk.WORD, font=("Consolas", 9))
        self.txt_resultado.pack(fill=tk.X)

    def _get_params(self):
        try:
            x0 = parse_float(self.x0_var.get(), 0.5)
            x1 = parse_float(self.x1_var.get(), 1.0)
            tol = parse_float(self.entry_tol.get(), 1e-9)
            max_iter = parse_int(self.entry_max_iter.get(), 100)
            if x0 == x1:
                messagebox.showwarning("Parámetros", "x₀ y x₁ deben ser distintos.")
                return 0.5, 1.0, 1e-9, 100
            return x0, x1, tol, max_iter
        except Exception:
            messagebox.showerror("Valores inválidos", "Revise x₀, x₁, tolerancia y máx. iter.")
            return 0.5, 1.0, 1e-9, 100

    def limpiar(self):
        self.x0_var.set("0.5")
        self.x1_var.set("1.0")
        self.entry_tol.delete(0, tk.END)
        self.entry_tol.insert(0, "1e-9")
        self.entry_max_iter.delete(0, tk.END)
        self.entry_max_iter.insert(0, "100")
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.ax1.clear()
        self.ax2.clear()
        self.txt_resultado.delete(1.0, tk.END)
        self.txt_resultado.insert(tk.END, "Valores reseteados. Ingrese parámetros y pulse Calcular.")
        self.canvas.draw()

    def _llenar_tabla_secante(self, iteraciones):
        for item in self.tree.get_children():
            self.tree.delete(item)
        if not iteraciones and getattr(self, "mensaje", None):
            msg = self.mensaje[:60] + "…" if len(self.mensaje) > 60 else self.mensaje
            self.tree.insert("", tk.END, values=("—", "—", "—", "—", "—", "—", msg))
            return
        for it in iteraciones:
            xnp1 = it.get("x_np1")
            err = it.get("error")
            err_rel_pct = (it.get("error_rel") * 100) if it.get("error_rel") is not None else None
            self.tree.insert("", tk.END, values=(
                it["n"], f"{it['x_nm1']:.8f}", f"{it['x_n']:.8f}",
                formato_numero(it.get("f(x_n)")),
                f"{xnp1:.8f}" if xnp1 is not None else "—",
                formato_numero(err), formato_numero(err_rel_pct) if err_rel_pct is not None else "—",
            ))

    def calcular_secante(self):
        x0, x1, self.tol, self.max_iter = self._get_params()
        t0 = time.perf_counter()
        self.iteraciones, self.raiz, self.mensaje, self.eval_count_secante = secante(
            x0, x1, f_secante_escalabilidad, self.tol, self.max_iter, retornar_eval_count=True
        )
        self.tiempo_secante = time.perf_counter() - t0
        self._llenar_tabla_secante(self.iteraciones)
        self._graficar_secantes(x0, x1)
        self.ax2.clear()
        self.ax2.set_title("Gráfica derecha: usar 'Secante vs Newton' para comparar")
        self._actualizar_resultado_solo_secante(x0, x1)
        self.canvas.draw()

    def comparar_newton(self):
        x0, x1, self.tol, self.max_iter = self._get_params()
        t0 = time.perf_counter()
        self.iteraciones, self.raiz, self.mensaje, self.eval_count_secante = secante(
            x0, x1, f_secante_escalabilidad, self.tol, self.max_iter, retornar_eval_count=True
        )
        self.tiempo_secante = time.perf_counter() - t0
        t1 = time.perf_counter()
        self.newton_iters, self.newton_raiz, _, self.eval_f_newton, self.eval_fp_newton = _newton_con_eval(
            x0, f_secante_escalabilidad, f_prime_secante_escalabilidad, self.tol, self.max_iter
        )
        self.tiempo_newton = time.perf_counter() - t1
        self._llenar_tabla_secante(self.iteraciones)
        self._graficar_secantes(x0, x1)
        self._graficar_comparativa_errores()
        self._actualizar_resultado_comparativo(x0, x1)

    def _graficar_secantes(self, x0, x1):
        self.ax1.clear()
        x_plot = np.linspace(0.1, 6, 400)
        y_f = np.array([f_secante_escalabilidad(xi) for xi in x_plot])
        self.ax1.plot(x_plot, y_f, "b-", lw=2, label="P(x)")
        self.ax1.axhline(0, color="gray", ls="--", alpha=0.7)
        for it in self.iteraciones:
            xa, xb = it["x_nm1"], it["x_n"]
            ya, yb = it["f(x_nm1)"], it["f(x_n)"]
            x_ext = np.linspace(min(xa, xb) - 0.3, max(xa, xb) + 0.5, 50)
            y_sec = recta_secante(xa, ya, xb, yb, x_ext)
            self.ax1.plot(x_ext, y_sec, "r-", alpha=0.6, lw=1)
            self.ax1.scatter([xa, xb], [ya, yb], c="red", s=25, zorder=5)
        if self.iteraciones:
            self.ax1.scatter([x0], [f_secante_escalabilidad(x0)], c="green", s=80, marker="o", label="x₀", zorder=6)
            self.ax1.scatter([x1], [f_secante_escalabilidad(x1)], c="orange", s=60, marker="s", label="x₁", zorder=6)
        if self.raiz is not None:
            self.ax1.axvline(self.raiz, color="green", ls=":", alpha=0.8, label=f"raíz ≈ {self.raiz:.6f}")
        self.ax1.set_xlabel("x (miles de usuarios)")
        self.ax1.set_ylabel("P(x)")
        self.ax1.set_title("P(x) y secantes en cada iteración")
        self.ax1.legend(loc="best", fontsize=7)
        self.ax1.grid(True, alpha=0.3)
        self.ax1.set_xlim(0.1, 6)

    def _graficar_comparativa_errores(self):
        self.ax2.clear()
        if len(self.iteraciones) >= 1:
            ns_s = [it["n"] for it in self.iteraciones if it.get("error") is not None]
            err_s = [it["error"] for it in self.iteraciones if it.get("error") is not None]
            if ns_s:
                self.ax2.semilogy(ns_s, err_s, "o-", label="Secante", color="C0")
        if self.newton_iters:
            ns_n = [it["n"] for it in self.newton_iters if it.get("error_abs") is not None]
            err_n = [it["error_abs"] for it in self.newton_iters if it.get("error_abs") is not None]
            if ns_n:
                self.ax2.semilogy(ns_n, err_n, "s-", label="Newton-Raphson", color="C1")
        self.ax2.axhline(self.tol, color="gray", ls="--", alpha=0.7, label=f"Tol. {self.tol:.0e}")
        self.ax2.set_xlabel("Iteración n")
        self.ax2.set_ylabel("Error (escala log)")
        self.ax2.set_title("Convergencia: Secante vs Newton-Raphson")
        self.ax2.legend(loc="best", fontsize=8)
        self.ax2.grid(True, alpha=0.3, which="both")

    def _actualizar_resultado_solo_secante(self, x0, x1):
        self.txt_resultado.delete(1.0, tk.END)
        if self.raiz is not None:
            self.txt_resultado.insert(tk.END, f"Raíz aproximada: {self.raiz:.8f}\n")
            self.txt_resultado.insert(tk.END, f"Número de iteraciones: {len(self.iteraciones)}\n")
            err_final = self.iteraciones[-1].get("error") if self.iteraciones else None
            self.txt_resultado.insert(tk.END, f"Error final: {formato_numero(err_final)}\n")
        else:
            self.txt_resultado.insert(tk.END, "Raíz: no encontrada.\n")
        self.txt_resultado.insert(tk.END, f"Evaluaciones de f: {self.eval_count_secante}\n")
        self.txt_resultado.insert(tk.END, f"Tiempo: {self.tiempo_secante*1000:.4f} ms\n")
        self.txt_resultado.insert(tk.END, f"Mensaje: {self.mensaje}\n")
        self.canvas.draw()
        self.after(50, lambda: animar_resultado(self.txt_resultado, COLOR_PANEL))

    def _actualizar_resultado_comparativo(self, x0, x1):
        self.txt_resultado.delete(1.0, tk.END)
        total_newton = self.eval_f_newton + self.eval_fp_newton
        texto = "=== Secante vs Newton-Raphson ===\n\n"
        col_fp = "Eval. f'"
        texto += f"{'Método':<18} {'Iteraciones':>12} {'Eval. f':>10} {col_fp:>10} {'Total evals':>12} {'Tiempo (ms)':>12}\n"
        texto += "-" * 76 + "\n"
        texto += f"{'Secante':<18} {len(self.iteraciones):>12} {self.eval_count_secante:>10} {'—':>10} {self.eval_count_secante:>12} {self.tiempo_secante*1000:>12.4f}\n"
        texto += f"{'Newton-Raphson':<18} {len(self.newton_iters):>12} {self.eval_f_newton:>10} {self.eval_fp_newton:>10} {total_newton:>12} {self.tiempo_newton*1000:>12.4f}\n\n"
        if self.raiz is not None:
            texto += f"Raíz Secante ≈ {self.raiz:.10f}\n"
        if self.newton_raiz is not None:
            texto += f"Raíz Newton ≈ {self.newton_raiz:.10f}\n"
        self.txt_resultado.insert(tk.END, texto)
        self.canvas.draw()
        self.after(50, lambda: animar_resultado(self.txt_resultado, COLOR_PANEL))


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Método de la Secante - Escalabilidad")
    root.geometry("1300x880")
    root.minsize(950, 650)
    aplicar_tema_moderno(root)
    AppSecante(root).pack(fill=tk.BOTH, expand=True)
    root.mainloop()


def _newton_con_eval(x0, f, f_prime, tol, max_iter):
    """Newton-Raphson contando evaluaciones de f y f'."""
    iteraciones = []
    eval_f = eval_fp = 0
    x = x0
    x_prev = None
    for n in range(1, max_iter + 1):
        fx = f(x)
        fpx = f_prime(x)
        eval_f += 1
        eval_fp += 1
        if abs(fpx) < 1e-15:
            iteraciones.append({"n": n, "x_n": x, "f(x_n)": fx, "f'(x_n)": fpx, "error_abs": None, "error_rel": None})
            return iteraciones, None, "f'(x_n) ≈ 0.", eval_f, eval_fp
        error_abs = abs(x - x_prev) if x_prev is not None else None
        error_rel = (error_abs / abs(x)) if (x_prev is not None and x != 0) else None
        iteraciones.append({"n": n, "x_n": x, "f(x_n)": fx, "f'(x_n)": fpx, "error_abs": error_abs, "error_rel": error_rel})
        if x_prev is not None and error_abs is not None and (error_abs < tol or (error_rel is not None and error_rel < tol)):
            return iteraciones, x, f"Convergencia (n={n}).", eval_f, eval_fp
        if abs(fx) < tol:
            return iteraciones, x, f"Convergencia |f(x)|<tol (n={n}).", eval_f, eval_fp
        x_prev = x
        x = x - fx / fpx
    return iteraciones, x_prev, f"Límite de {max_iter} iteraciones.", eval_f, eval_fp