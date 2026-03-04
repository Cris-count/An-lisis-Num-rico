"""Preferencias guardadas: tema (claro/oscuro) y mensaje de bienvenida."""
import json
import os

CONFIG_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(CONFIG_DIR, "config.json")

TEMA_OSCURO = "oscuro"
TEMA_CLARO = "claro"
BIENVENIDA_KEY = "bienvenida_mostrada"


def _cargar():
    try:
        if os.path.isfile(CONFIG_PATH):
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
    except (json.JSONDecodeError, OSError):
        pass
    return {}


def _guardar(data):
    try:
        with open(CONFIG_PATH, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
    except OSError:
        pass


def obtener_tema():
    """Devuelve 'oscuro' o 'claro' según lo guardado."""
    return _cargar().get("tema", TEMA_OSCURO)


def guardar_tema(tema):
    """Guarda preferencia de tema."""
    d = _cargar()
    d["tema"] = tema
    _guardar(d)


def bienvenida_ya_mostrada(clave):
    """True si ya se mostró el mensaje de bienvenida para esa clave (p. ej. 'biseccion')."""
    d = _cargar()
    return d.get(BIENVENIDA_KEY, {}).get(clave, False)


def marcar_bienvenida_mostrada(clave):
    """Marca que se mostró la bienvenida para esa clave."""
    d = _cargar()
    if BIENVENIDA_KEY not in d:
        d[BIENVENIDA_KEY] = {}
    d[BIENVENIDA_KEY][clave] = True
    _guardar(d)
