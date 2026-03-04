"""Exportar tabla de iteraciones a CSV."""
import csv
import tkinter as tk
from tkinter import filedialog, messagebox


def exportar_treeview_a_csv(tree, nombre_sugerido="iteraciones"):
    """Pide ruta al usuario y guarda el contenido del Treeview en CSV."""
    path = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV", "*.csv"), ("Todos", "*.*")],
        initialfile=nombre_sugerido,
    )
    if not path:
        return
    try:
        columnas = tree["columns"]
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(columnas)
            for item in tree.get_children():
                w.writerow(tree.item(item, "values"))
        messagebox.showinfo("Exportar", f"Guardado en:\n{path}")
    except OSError as e:
        messagebox.showerror("Error", f"No se pudo guardar:\n{e}")
