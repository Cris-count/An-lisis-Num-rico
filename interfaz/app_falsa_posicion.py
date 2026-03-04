"""Ventana Bisección y Falsa Posición: f(x) = x³ - 6x² + 11x - 6.5."""
import time
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure

from metodos import biseccion, falsa_posicion
from funciones import f_polinomio_cubico
from utils import parse_float, parse_int, formato_numero
from .tema import aplicar_tema_moderno, animar_resultado, COLOR_PANEL
from .exportar import exportar_treeview_a_csv
from .preferencias import bienvenida_ya_mostrada, marcar_bienvenida_mostrada


class AppFalsaPosicion(ttk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        if isinstance(parent, (tk.Tk, tk.Toplevel)):
            aplicar_tema_moderno(parent)
            parent.title("Bisección y Falsa Posición - f(x) = x³ - 6x² + 11x - 6.5")
            parent.geometry("1200x800")
            parent.minsize(900, 600)
        self.a, self.b = 2.0, 4.0
        self.tol = 1e-6
        self.max_iter = 100
        self.iteraciones = []
        self.raiz = None
        self.mensaje = ""
        self.iter_bis = []
        self.iter_fp = []
        self.raiz_bis = self.raiz_fp = None
        self._crear_widgets()
        self.after(100, self._mostrar_bienvenida)

    def _mostrar_bienvenida(self):
        if not bienvenida_ya_mostrada("falsa_posicion"):
            messagebox.showinfo(
                "Bisección y Falsa Posición",
                "Compara Bisección y Falsa Posición sobre f(x) = x³ - 6x² + 11x - 6.5.\n\n"
                "Elige un método o «Comparar ambos» y pulsa Calcular.",
            )
            marcar_bienvenida_mostrada("falsa_posicion")

    def _crear_widgets(self):
        frame_entrada = ttk.LabelFrame(self, text="Panel de entrada", padding=10)
        frame_entrada.pack(fill=tk.X, padx=10, pady=5)
        fila1 = ttk.Frame(frame_entrada)
        fila1.pack(fill=tk.X)
        ttk.Label(fila1, text="Función: f(x) = x³ - 6x² + 11x - 6.5").pack(side=tk.LEFT, padx=(0, 20))
        ttk.Label(fila1, text="a:").pack(side=tk.LEFT, padx=(10, 2))
        self.entry_a = ttk.Entry(fila1, width=8)
        self.entry_a.insert(0, "2.0")
        self.entry_a.pack(side=tk.LEFT, padx=2)
        ttk.Label(fila1, text="b:").pack(side=tk.LEFT, padx=(8, 2))
        self.entry_b = ttk.Entry(fila1, width=8)
        self.entry_b.insert(0, "4.0")
        self.entry_b.pack(side=tk.LEFT, padx=2)
        ttk.Label(fila1, text="Tolerancia:").pack(side=tk.LEFT, padx=(10, 2))
        self.entry_tol = ttk.Entry(fila1, width=10)
        self.entry_tol.insert(0, "1e-6")
        self.entry_tol.pack(side=tk.LEFT, padx=2)
        ttk.Label(fila1, text="Máx. iter:").pack(side=tk.LEFT, padx=(10, 2))
        self.entry_max_iter = ttk.Entry(fila1, width=6)
        self.entry_max_iter.insert(0, "100")
        self.entry_max_iter.pack(side=tk.LEFT, padx=2)
        fila2 = ttk.Frame(frame_entrada)
        fila2.pack(fill=tk.X, pady=(8, 0))
        self.metodo_var = tk.StringVar(value="biseccion")
        ttk.Radiobutton(fila2, text="Bisección", variable=self.metodo_var, value="biseccion").pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(fila2, text="Falsa Posición", variable=self.metodo_var, value="falsa_posicion").pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(fila2, text="Comparar ambos", variable=self.metodo_var, value="comparar").pack(side=tk.LEFT, padx=5)
        ttk.Button(fila2, text="Calcular", command=self.calcular).pack(side=tk.LEFT, padx=15)
        ttk.Button(fila2, text="Limpiar", command=self.limpiar).pack(side=tk.LEFT, padx=5)
        ttk.Button(fila2, text="Exportar CSV", command=lambda: exportar_treeview_a_csv(self.tree, "falsa_posicion_iteraciones")).pack(side=tk.LEFT, padx=5)

        paned = ttk.PanedWindow(self, orient=tk.VERTICAL)
        paned.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self.frame_tabla = ttk.LabelFrame(paned, text="Tabla: n, x_n, f(x_n), Error abs., Error rel. (%)", padding=5)
        paned.add(self.frame_tabla, weight=1)
        columnas = ("n", "x_n", "f(x_n)", "Error abs.", "Error rel. (%)")
        self.tree = ttk.Treeview(self.frame_tabla, columns=columnas, show="headings", height=8)
        for col in columnas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=110)
        scroll_tabla = ttk.Scrollbar(self.frame_tabla, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll_tabla.set)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scroll_tabla.pack(side=tk.RIGHT, fill=tk.Y)

        frame_graficas = ttk.Frame(paned)
        paned.add(frame_graficas, weight=2)
        fig = Figure(figsize=(12, 5), dpi=100)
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
            a = parse_float(self.entry_a.get(), 2.0)
            b = parse_float(self.entry_b.get(), 4.0)
            tol = parse_float(self.entry_tol.get(), 1e-6)
            max_iter = parse_int(self.entry_max_iter.get(), 100)
            if a >= b:
                messagebox.showwarning("Parámetros", "El valor 'a' debe ser menor que 'b'.")
                return 2.0, 4.0, 1e-6, 100
            return a, b, tol, max_iter
        except Exception:
            messagebox.showerror("Valores inválidos", "Revise a, b, tolerancia y máx. iter.")
            return 2.0, 4.0, 1e-6, 100

    def limpiar(self):
        for w in (self.entry_a, self.entry_b, self.entry_tol, self.entry_max_iter):
            w.delete(0, tk.END)
        self.entry_a.insert(0, "2.0")
        self.entry_b.insert(0, "4.0")
        self.entry_tol.insert(0, "1e-6")
        self.entry_max_iter.insert(0, "100")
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
                it["n"], f"{it['c']:.8f}", formato_numero(it["f(c)"]),
                formato_numero(it["error_abs"]), formato_numero(err_rel_pct) if err_rel_pct is not None else "—",
            ))

    def calcular(self):
        self.a, self.b, self.tol, self.max_iter = self._get_params()
        metodo = self.metodo_var.get()
        t0 = time.perf_counter()
        if metodo == "comparar":
            self.iter_bis, self.raiz_bis, _ = biseccion(self.a, self.b, f_polinomio_cubico, self.tol, self.max_iter)
            self.iter_fp, self.raiz_fp, _ = falsa_posicion(self.a, self.b, f_polinomio_cubico, self.tol, self.max_iter)
            self.tiempo_ejec = time.perf_counter() - t0
            if len(self.iter_fp) >= len(self.iter_bis):
                self._llenar_tabla(self.iter_fp)
                self.frame_tabla.config(text="Tabla: Falsa Posición")
            else:
                self._llenar_tabla(self.iter_bis)
                self.frame_tabla.config(text="Tabla: Bisección")
            self._graficar_comparar()
            self._actualizar_comparar()
            return
        if metodo == "biseccion":
            self.iteraciones, self.raiz, self.mensaje = biseccion(self.a, self.b, f_polinomio_cubico, self.tol, self.max_iter)
        else:
            self.iteraciones, self.raiz, self.mensaje = falsa_posicion(self.a, self.b, f_polinomio_cubico, self.tol, self.max_iter)
        self.tiempo_ejec = time.perf_counter() - t0
        self._llenar_tabla(self.iteraciones)
        self._graficar_fx()
        self._graficar_convergencia()
        self._actualizar_resultado()

    def _graficar_fx(self):
        self.ax1.clear()
        x = [self.a + (self.b - self.a) * i / 200 for i in range(201)]
        y = [f_polinomio_cubico(xi) for xi in x]
        self.ax1.plot(x, y, "b-", lw=2, label="f(x)")
        self.ax1.axhline(0, color="gray", ls="--", alpha=0.7)
        if self.iteraciones:
            cs = [it["c"] for it in self.iteraciones]
            self.ax1.scatter(cs, [f_polinomio_cubico(c) for c in cs], c="red", s=30, zorder=5, label="Iteraciones")
            if self.raiz is not None:
                self.ax1.axvline(self.raiz, color="green", ls=":", alpha=0.8, label=f"raíz ≈ {self.raiz:.6f}")
        self.ax1.set_xlabel("x")
        self.ax1.set_ylabel("f(x)")
        self.ax1.set_title("f(x) = x³ - 6x² + 11x - 6.5 e iteraciones")
        self.ax1.legend(loc="best", fontsize=8)
        self.ax1.grid(True, alpha=0.3)
        self.ax1.set_xlim(self.a - 0.1, self.b + 0.1)

    def _graficar_convergencia(self):
        self.ax2.clear()
        if len(self.iteraciones) < 2:
            return
        ns = [it["n"] for it in self.iteraciones if it["error_abs"] is not None]
        err_abs = [it["error_abs"] for it in self.iteraciones if it["error_abs"] is not None]
        err_rel = [it["error_rel"] for it in self.iteraciones if it["error_rel"] is not None]
        if ns:
            self.ax2.semilogy(ns, err_abs, "o-", label="Error absoluto", color="C0")
            self.ax2.semilogy(ns, err_rel, "s-", label="Error relativo", color="C1")
            self.ax2.axhline(self.tol, color="gray", ls="--", alpha=0.7, label=f"Tol. {self.tol:.0e}")
        self.ax2.set_xlabel("Iteración n")
        self.ax2.set_ylabel("Error")
        self.ax2.set_title("Convergencia del error")
        self.ax2.legend(loc="best", fontsize=8)
        self.ax2.grid(True, alpha=0.3)

    def _graficar_comparar(self):
        self.ax1.clear()
        x = [self.a + (self.b - self.a) * i / 200 for i in range(201)]
        self.ax1.plot(x, [f_polinomio_cubico(xi) for xi in x], "b-", lw=2, label="f(x)")
        self.ax1.axhline(0, color="gray", ls="--", alpha=0.7)
        if self.iter_bis:
            cs_b = [it["c"] for it in self.iter_bis]
            self.ax1.scatter(cs_b, [f_polinomio_cubico(c) for c in cs_b], c="C0", s=25, zorder=5, label="Bisección", marker="o")
        if self.iter_fp:
            cs_f = [it["c"] for it in self.iter_fp]
            self.ax1.scatter(cs_f, [f_polinomio_cubico(c) for c in cs_f], c="C1", s=25, zorder=5, label="Falsa Posición", marker="s")
        self.ax1.set_xlabel("x")
        self.ax1.set_ylabel("f(x)")
        self.ax1.set_title("Bisección vs Falsa Posición")
        self.ax1.legend(loc="best", fontsize=8)
        self.ax1.grid(True, alpha=0.3)
        self.ax1.set_xlim(self.a - 0.1, self.b + 0.1)

        self.ax2.clear()
        if self.iter_bis:
            ns_b = [it["n"] for it in self.iter_bis if it["error_abs"] is not None]
            eb = [it["error_abs"] for it in self.iter_bis if it["error_abs"] is not None]
            if ns_b:
                self.ax2.semilogy(ns_b, eb, "o-", label="Error Bisección", color="C0")
        if self.iter_fp:
            ns_f = [it["n"] for it in self.iter_fp if it["error_abs"] is not None]
            ef = [it["error_abs"] for it in self.iter_fp if it["error_abs"] is not None]
            if ns_f:
                self.ax2.semilogy(ns_f, ef, "s-", label="Error Falsa Posición", color="C1")
        self.ax2.axhline(self.tol, color="gray", ls="--", alpha=0.7)
        self.ax2.set_xlabel("Iteración n")
        self.ax2.set_ylabel("Error (abs.)")
        self.ax2.set_title("Convergencia: Bisección vs Falsa Posición")
        self.ax2.legend(loc="best", fontsize=8)
        self.ax2.grid(True, alpha=0.3)

    def _actualizar_resultado(self):
        self.txt_resultado.delete(1.0, tk.END)
        if self.raiz is not None:
            self.txt_resultado.insert(tk.END, f"Raíz aproximada: {self.raiz:.8f}\n")
            self.txt_resultado.insert(tk.END, f"Iteraciones: {len(self.iteraciones)}\n")
            self.txt_resultado.insert(tk.END, f"Error final: {formato_numero(self.iteraciones[-1].get('error_abs'))}\n")
        else:
            self.txt_resultado.insert(tk.END, "Raíz: no encontrada.\n")
        if hasattr(self, "tiempo_ejec"):
            self.txt_resultado.insert(tk.END, f"Tiempo: {self.tiempo_ejec*1000:.4f} ms\n")
        self.txt_resultado.insert(tk.END, f"Mensaje: {self.mensaje}\n")
        self.canvas.draw()
        self.after(50, lambda: animar_resultado(self.txt_resultado, COLOR_PANEL))

    def _actualizar_comparar(self):
        self.txt_resultado.delete(1.0, tk.END)
        texto = "=== COMPARACIÓN ===\n\n"
        if self.raiz_bis is not None:
            texto += f"Bisección: raíz ≈ {self.raiz_bis:.8f}  |  iter = {len(self.iter_bis)}\n"
        else:
            texto += "Bisección: no convergió.\n"
        if self.raiz_fp is not None:
            texto += f"Falsa Posición: raíz ≈ {self.raiz_fp:.8f}  |  iter = {len(self.iter_fp)}\n"
        else:
            texto += "Falsa Posición: no convergió.\n"
        if hasattr(self, "tiempo_ejec"):
            texto += f"\nTiempo total: {self.tiempo_ejec*1000:.4f} ms\n"
        self.txt_resultado.insert(tk.END, texto)
        self.canvas.draw()
        self.after(50, lambda: animar_resultado(self.txt_resultado, COLOR_PANEL))


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Bisección y Falsa Posición - f(x) = x³ - 6x² + 11x - 6.5")
    root.geometry("1200x800")
    root.minsize(900, 600)
    aplicar_tema_moderno(root)
    AppFalsaPosicion(root).pack(fill=tk.BOTH, expand=True)
    root.mainloop()
