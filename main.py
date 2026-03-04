#!/usr/bin/env python3
"""
Punto de entrada del proyecto Métodos Numéricos.
Ejecutar desde la carpeta An-lisis-Num-rico:
  python main.py
O desde cualquier ruta:
  python -m An-lisis-Num-rico.main
"""
import os
import sys

# Ir al directorio del proyecto para imports y assets
_script_dir = os.path.dirname(os.path.abspath(__file__))
if _script_dir:
    os.chdir(_script_dir)
    if _script_dir not in sys.path:
        sys.path.insert(0, _script_dir)

if __name__ == "__main__":
    try:
        from interfaz.gui_principal import main_gui
        main_gui()
    except Exception as e:
        import traceback
        traceback.print_exc()
        try:
            import tkinter as tk
            from tkinter import messagebox
            root = tk.Tk()
            root.withdraw()
            messagebox.showerror("Error al iniciar", str(e))
            root.destroy()
        except Exception:
            pass
        sys.exit(1)
