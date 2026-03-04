"""Ventana de aplicación del método de Bisección (factor de carga óptimo en caché)."""
import time
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure

from metodos import biseccion
from funciones import T_cache, f_cache
from utils import parse_float, parse_int, formato_numero
from .tema import aplicar_tema_moderno, animar_resultado, COLOR_PANEL
from .exportar import exportar_treeview_a_csv
from .preferencias import bienvenida_ya_mostrada, marcar_bienvenida_mostrada


class AppBiseccion(ttk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        if isinstance(parent, (tk.Tk, tk.Toplevel)):
            aplicar_tema_moderno(parent)
            parent.title("Método de Bisección - Factor de carga óptimo (caché)")
            parent.geometry("1200x800")
            parent.minsize(900, 600)
        self.a, self.b = 0.5, 2.5
        self.tol = 1e-6
        self.max_iter = 100
        self.iteraciones = []
        self.lambda_opt = None
        self.mensaje = ""
        self._crear_widgets()
        self.after(100, self._mostrar_bienvenida)

    def _mostrar_bienvenida(self):
        if not bienvenida_ya_mostrada("biseccion"):
            messagebox.showinfo(
                "Bisección",
                "Aquí puedes calcular el factor de carga óptimo en caché.\n\n"
                "Ingresa el intervalo [a, b], tolerancia y máx. iteraciones, luego pulsa Calcular.\n"
                "Verás la tabla de iteraciones y las gráficas.",
            )
            marcar_bienvenida_mostrada("biseccion")

    def _crear_widgets(self):
        frame_entrada = ttk.LabelFrame(self, text="Panel de entrada", padding=10)
        frame_entrada.pack(fill=tk.X, padx=10, pady=5)
        fila1 = ttk.Frame(frame_entrada)
        fila1.pack(fill=tk.X)
        ttk.Label(fila1, text="Función: f(λ) = 1.6λ - 3.2 + 1/(λ+1) = 0").pack(side=tk.LEFT, padx=(0, 15))
        ttk.Label(fila1, text="a:").pack(side=tk.LEFT, padx=(5, 2))
        self.entry_a = ttk.Entry(fila1, width=8)
        self.entry_a.insert(0, "0.5")
        self.entry_a.pack(side=tk.LEFT, padx=2)
        ttk.Label(fila1, text="b:").pack(side=tk.LEFT, padx=(8, 2))
        self.entry_b = ttk.Entry(fila1, width=8)
        self.entry_b.insert(0, "2.5")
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
        ttk.Button(fila2, text="Calcular", command=self.calcular).pack(side=tk.LEFT, padx=5)
        ttk.Button(fila2, text="Limpiar", command=self.limpiar).pack(side=tk.LEFT, padx=5)
        ttk.Button(fila2, text="Exportar CSV", command=lambda: exportar_treeview_a_csv(self.tree, "biseccion_iteraciones")).pack(side=tk.LEFT, padx=5)

        paned = ttk.PanedWindow(self, orient=tk.VERTICAL)
        paned.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        frame_tabla = ttk.LabelFrame(paned, text="Tabla de iteraciones (n, a, b, c, f(c), Error abs., Error rel.)", padding=5)
        paned.add(frame_tabla, weight=1)
        columnas = ("n", "a", "b", "c", "f(c)", "Error abs.", "Error rel.")
        self.tree = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=8)
        for col in columnas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        scroll_tabla = ttk.Scrollbar(frame_tabla, orient=tk.VERTICAL, command=self.tree.yview)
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

        frame_res = ttk.LabelFrame(self, text="Resultado e interpretación", padding=10)
        frame_res.pack(fill=tk.X, padx=10, pady=5)
        self.txt_resultado = scrolledtext.ScrolledText(frame_res, height=6, wrap=tk.WORD, font=("Consolas", 9))
        self.txt_resultado.pack(fill=tk.X)

    def _get_params(self):
        try:
            a = parse_float(self.entry_a.get(), 0.5)
            b = parse_float(self.entry_b.get(), 2.5)
            tol = parse_float(self.entry_tol.get(), 1e-6)
            max_iter = parse_int(self.entry_max_iter.get(), 100)
            if a >= b:
                messagebox.showwarning("Parámetros", "El valor 'a' debe ser menor que 'b'.")
                return 0.5, 2.5, 1e-6, 100
            return a, b, tol, max_iter
        except Exception:
            messagebox.showerror("Valores inválidos", "Revise que a, b, tolerancia y máx. iter. sean números válidos.")
            return 0.5, 2.5, 1e-6, 100

    def limpiar(self):
        self.entry_a.delete(0, tk.END)
        self.entry_a.insert(0, "0.5")
        self.entry_b.delete(0, tk.END)
        self.entry_b.insert(0, "2.5")
        self.entry_tol.delete(0, tk.END)
        self.entry_tol.insert(0, "1e-6")
        self.entry_max_iter.delete(0, tk.END)
        self.entry_max_iter.insert(0, "100")
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.ax1.clear()
        self.ax2.clear()
        self.txt_resultado.delete(1.0, tk.END)
        self.txt_resultado.insert(tk.END, "Valores reseteados. Ingrese a, b (intervalo) y pulse Calcular.")
        if hasattr(self, "canvas") and self.canvas:
            self.canvas.draw()

    def calcular(self):
        self.a, self.b, self.tol, self.max_iter = self._get_params()
        t0 = time.perf_counter()
        self.iteraciones, self.lambda_opt, self.mensaje = biseccion(
            self.a, self.b, f_cache, self.tol, self.max_iter
        )
        self.tiempo_ejec = time.perf_counter() - t0
        for item in self.tree.get_children():
            self.tree.delete(item)
        if not self.iteraciones:
            self.tree.insert("", tk.END, values=("—", "—", "—", "—", "—", "—", self.mensaje[:60] + "…" if len(self.mensaje) > 60 else self.mensaje))
        else:
            for it in self.iteraciones:
                err_abs = it["error_abs"] if it["error_abs"] is not None else "—"
                err_rel = it["error_rel"] if it["error_rel"] is not None else "—"
                if isinstance(err_abs, float):
                    err_abs = f"{err_abs:.2e}"
                if isinstance(err_rel, float):
                    err_rel = f"{err_rel:.2e}"
                self.tree.insert("", tk.END, values=(
                    it["n"], f"{it['a']:.6f}", f"{it['b']:.6f}", f"{it['c']:.6f}",
                    f"{it['f(c)']:.2e}", err_abs, err_rel,
                ))
        self._graficar_T_lambda()
        self._graficar_convergencia()
        self._actualizar_resultado()

    def _graficar_T_lambda(self):
        self.ax1.clear()
        lo, hi = self.a, self.b
        lam = [lo + (hi - lo) * i / 300 for i in range(301)]
        T_vals = [T_cache(x) for x in lam]
        self.ax1.plot(lam, T_vals, "b-", lw=2, label="T(λ)")
        self.ax1.axhline(0, color="gray", ls="--", alpha=0.7)
        if self.iteraciones:
            cs = [it["c"] for it in self.iteraciones]
            T_cs = [T_cache(c) for c in cs]
            self.ax1.scatter(cs, T_cs, c="red", s=30, zorder=5, label="Iteraciones")
            if self.lambda_opt is not None:
                self.ax1.axvline(self.lambda_opt, color="green", ls=":", alpha=0.8, label=f"λ_opt ≈ {self.lambda_opt:.6f}")
        self.ax1.set_xlabel("λ (factor de carga)")
        self.ax1.set_ylabel("T(λ)")
        self.ax1.set_title("Tiempo de búsqueda T(λ) e iteraciones")
        self.ax1.legend(loc="best", fontsize=8)
        self.ax1.grid(True, alpha=0.3)
        self.ax1.set_xlim(lo - 0.1, hi + 0.1)

    def _graficar_convergencia(self):
        self.ax2.clear()
        if len(self.iteraciones) < 2:
            self.ax2.set_title("Convergencia del error (se necesitan al menos 2 iteraciones)")
            return
        ns = [it["n"] for it in self.iteraciones if it["error_abs"] is not None]
        err_abs = [it["error_abs"] for it in self.iteraciones if it["error_abs"] is not None]
        err_rel = [it["error_rel"] for it in self.iteraciones if it["error_rel"] is not None]
        if ns:
            self.ax2.semilogy(ns, err_abs, "o-", label="Error absoluto", color="C0")
            self.ax2.semilogy(ns, err_rel, "s-", label="Error relativo", color="C1")
            self.ax2.axhline(self.tol, color="gray", ls="--", alpha=0.7, label=f"Tolerancia {self.tol:.0e}")
        self.ax2.set_xlabel("Iteración n")
        self.ax2.set_ylabel("Error")
        self.ax2.set_title("Convergencia del error")
        self.ax2.legend(loc="best", fontsize=8)
        self.ax2.grid(True, alpha=0.3)

    def _actualizar_resultado(self):
        self.txt_resultado.delete(1.0, tk.END)
        if self.lambda_opt is None:
            self.txt_resultado.insert(tk.END, self.mensaje + "\n\nCompruebe que f(a) y f(b) tengan signos opuestos en [a, b].")
            if hasattr(self, "tiempo_ejec"):
                self.txt_resultado.insert(tk.END, f"\nTiempo: {self.tiempo_ejec*1000:.4f} ms")
            return
        T_opt = T_cache(self.lambda_opt)
        texto = f"Raíz aproximada (λ óptimo): {self.lambda_opt:.8f}\n"
        texto += f"Número de iteraciones: {len(self.iteraciones)}\n"
        if self.iteraciones:
            texto += f"Error final: {formato_numero(self.iteraciones[-1].get('error_abs'))}\n"
        if hasattr(self, "tiempo_ejec"):
            texto += f"Tiempo de ejecución: {self.tiempo_ejec*1000:.4f} ms\n"
        texto += f"Mensaje: {self.mensaje}\n\nT(λ_opt) ≈ {T_opt:.8f}\n\n"
        texto += "Interpretación: λ es el factor de carga; el valor encontrado minimiza T(λ).\n"
        self.txt_resultado.insert(tk.END, texto)
        self.canvas.draw()
        # Resalte breve al mostrar resultado (poca animación)
        self.after(50, lambda: animar_resultado(self.txt_resultado, COLOR_PANEL))


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Método de Bisección - Factor de carga óptimo (caché)")
    root.geometry("1200x800")
    root.minsize(900, 600)
    aplicar_tema_moderno(root)
    AppBiseccion(root).pack(fill=tk.BOTH, expand=True)
    root.mainloop()
