"""
Genera la imagen predeterminada de la pantalla de inicio (logo/hero).
Estilo diagrama API: gradiente púrpura/azul, hub central, 5 nodos con líneas.
"""
from PIL import Image, ImageDraw, ImageFont

ANCHO = 460
ALTO = 220
# Paleta tipo API: púrpura/azul, magenta y naranja
COLOR_TOP = (99, 102, 241)          # #6366f1 indigo
COLOR_BOTTOM = (139, 92, 246)       # #8b5cf6 violeta
COLOR_BLANCO = (255, 255, 255)
COLOR_TEXTO_HUB = (67, 56, 202)     # #4338ca azul oscuro
COLOR_MAGENTA = (236, 72, 153)      # #ec4899
COLOR_NARANJA = (249, 115, 22)      # #f97316
COLOR_VIOLETA = (168, 85, 247)      # #a855f7
NODOS_COLORS = [(236, 72, 153), (249, 115, 22), (99, 102, 241), (168, 85, 247), (236, 72, 153)]


def _gradiente_vertical(im, color_top, color_bottom):
    for y in range(ALTO):
        t = y / (ALTO - 1) if ALTO > 1 else 0
        r = int(color_top[0] * (1 - t) + color_bottom[0] * t)
        g = int(color_top[1] * (1 - t) + color_bottom[1] * t)
        b = int(color_top[2] * (1 - t) + color_bottom[2] * t)
        for x in range(ANCHO):
            im.putpixel((x, y), (r, g, b))


def crear_imagen_inicio():
    """
    Crea la imagen de bienvenida estilo diagrama API:
    gradiente púrpura/azul, nube central (hub), 5 círculos (nodos) con líneas de conexión.
    """
    im = Image.new("RGB", (ANCHO, ALTO))
    draw = ImageDraw.Draw(im)
    _gradiente_vertical(im, COLOR_TOP, COLOR_BOTTOM)

    cx, cy_hub = ANCHO // 2, 52
    r_hub = 44
    # Nube/hub central (elipse clara)
    draw.ellipse([cx - r_hub - 20, cy_hub - r_hub // 2, cx + r_hub + 20, cy_hub + r_hub], fill=COLOR_BLANCO, outline=(226, 232, 240))
    try:
        font_titulo = ImageFont.truetype("segoeui.ttf", 22)
        font_sub = ImageFont.truetype("segoeui.ttf", 11)
    except OSError:
        font_titulo = ImageFont.load_default()
        font_sub = font_titulo
    titulo = "Métodos Numéricos"
    sub = "Raíces de ecuaciones"
    try:
        bbox_t = draw.textbbox((0, 0), titulo, font=font_titulo)
        w_t = bbox_t[2] - bbox_t[0]
    except (TypeError, AttributeError):
        w_t = len(titulo) * 12
    draw.text(((ANCHO - w_t) // 2, cy_hub - 18), titulo, fill=COLOR_TEXTO_HUB, font=font_titulo)
    try:
        bbox_s = draw.textbbox((0, 0), sub, font=font_sub)
        w_s = bbox_s[2] - bbox_s[0]
    except (TypeError, AttributeError):
        w_s = len(sub) * 6
    draw.text(((ANCHO - w_s) // 2, cy_hub + 4), sub, fill=(100, 116, 139), font=font_sub)

    # 5 nodos en fila, con líneas desde el hub
    num_nodos = 5
    radio_nodo = 22
    y_nodos = 165
    paso = (ANCHO - 40) // (num_nodos + 1)
    posiciones = [(20 + paso * (i + 1), y_nodos) for i in range(num_nodos)]
    for i, (nx, ny) in enumerate(posiciones):
        draw.line([(cx, cy_hub + r_hub), (nx, ny - radio_nodo)], fill=COLOR_BLANCO, width=2)
        color_nodo = NODOS_COLORS[i % len(NODOS_COLORS)]
        draw.ellipse([nx - radio_nodo, ny - radio_nodo, nx + radio_nodo, ny + radio_nodo],
                     fill=COLOR_BLANCO, outline=color_nodo, width=3)
    labels = ["Bisección", "F.Pos.", "P.Fijo", "Newton", "Secante"]
    for i, (nx, ny) in enumerate(posiciones):
        lb = labels[i] if i < len(labels) else ""
        try:
            bbox = draw.textbbox((0, 0), lb, font=font_sub)
            w = bbox[2] - bbox[0]
        except (TypeError, AttributeError):
            w = len(lb) * 5
        draw.text((nx - w // 2, ny + radio_nodo + 4), lb, fill=COLOR_BLANCO, font=font_sub)

    return im


def obtener_photoimage(root):
    """
    Devuelve un tkinter.PhotoImage de la imagen de inicio para usar en un Label.
    Hay que mantener una referencia al PhotoImage donde se use.
    """
    from PIL import ImageTk
    im = crear_imagen_inicio()
    return ImageTk.PhotoImage(im)


def generar_icono_ventana():
    """Genera icono .ico para la ventana (32x32) y devuelve ruta. Crea en assets si no existe."""
    import os
    from PIL import Image, ImageDraw
    dir_assets = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
    path_ico = os.path.join(dir_assets, "icon.ico")
    if os.path.isfile(path_ico):
        return path_ico
    os.makedirs(dir_assets, exist_ok=True)
    size = 32
    im = Image.new("RGB", (size, size), (15, 23, 42))
    draw = ImageDraw.Draw(im)
    # Círculo/forma simple azul
    margin = 4
    draw.ellipse([margin, margin, size - margin, size - margin], outline=(59, 130, 246), width=2)
    draw.line([10, 16, 22, 16], fill=(59, 130, 246), width=1)
    im = im.resize((32, 32))
    im.save(path_ico, format="ICO")
    return path_ico
