"""
Utilidades de validación y formato para la interfaz.
Acepta coma o punto decimal en entradas.
"""


def parse_float(s: str, default: float) -> float:
    """Convierte string a float; acepta coma o punto. Si falla, retorna default."""
    if not s or not str(s).strip():
        return default
    try:
        return float(str(s).strip().replace(",", "."))
    except ValueError:
        return default


def parse_int(s: str, default: int) -> int:
    """Convierte string a int. Si falla, retorna default."""
    if not s or not str(s).strip():
        return default
    try:
        return int(str(s).strip())
    except ValueError:
        return default


def validar_intervalo(a: float, b: float) -> bool:
    """Retorna True si a < b."""
    return a < b


def formato_numero(v, precision_normal: int = 8, umbral_cient: float = 1e4):
    """
    Formato para mostrar números en tablas/resultados.
    None → "—". Floats pequeños/grandes en notación científica.
    """
    if v is None:
        return "—"
    if isinstance(v, float):
        if v == 0 or (1e-4 <= abs(v) <= umbral_cient):
            return f"{v:.{precision_normal}f}"
        return f"{v:.4e}"
    return str(v)
