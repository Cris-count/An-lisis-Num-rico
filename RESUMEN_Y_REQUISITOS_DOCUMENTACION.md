# Resumen del README y requisitos para la documentación

## 1. Resumen del README

### Qué es el proyecto
- **Aplicación con interfaz gráfica** para resolver ecuaciones no lineales.
- Usa **métodos numéricos de búsqueda de raíces**: Bisección, Falsa Posición, Punto Fijo, Newton-Raphson y Secante.

### Estructura del proyecto
| Carpeta/archivo | Contenido |
|-----------------|-----------|
| `metodos/` | Algoritmos puros de cada método |
| `interfaz/` | GUI: ventana principal y ventana por método |
| `funciones/` | Definiciones de f(x), g(x), T(λ), etc. por problema |
| `utils/` | Validaciones y formato de números |
| `tests/` | Pruebas unitarias |
| `main.py` | Punto de entrada de la aplicación |
| `requirements.txt` | Dependencias Python |
| `README.md` | Documentación principal |

### Requisitos técnicos
- **Python 3.8+**
- **tkinter** (incluido con Python)
- **matplotlib**
- **numpy**
- Opcionales (en `requirements.txt`): opencv-python, Pillow

### Instalación
```bash
cd An-lisis-Num-rico   # o proyecto_metodos_numericos
pip install -r requirements.txt
```

### Ejecución
```bash
python main.py
```
Se abre la ventana principal; cada método tiene su botón/pestaña y abre una ventana con parámetros, tabla de iteraciones y gráficas.

### Métodos y problemas asociados
- **Bisección**: factor de carga óptimo en caché — f(λ) = T'(λ) = 0.
- **Bisección y Falsa Posición**: mismo polinomio f(x) = x³ - 6x² + 11x - 6.5.
- **Punto Fijo**: x = g(x) = 0.5·cos(x) + 1.5 (crecimiento de base de datos).
- **Newton-Raphson**: T(n) = n³ - 8n² + 20n - 16 = 0 (concurrencia); comparación con Secante.
- **Secante**: P(x) = x·e^(-x/2) - 0.3 = 0 (escalabilidad); comparación con Newton-Raphson.

### Tests
```bash
python -m pytest tests/ -v
```

---

## 2. Requisitos para la documentación “Cómo funciona”

Para documentar bien el funcionamiento del proyecto, la documentación debería incluir:

### 2.1 Descripción general
- **Objetivo**: resolver f(x) = 0 (o x = g(x)) con métodos numéricos.
- **Flujo**: el usuario elige método → introduce datos (intervalo, x₀, tolerancia, máx. iteraciones) → pulsa Calcular → ve tabla de iteraciones, resultado y gráficas.

### 2.2 Por cada método
- **Entrada**: qué datos pide (intervalo [a,b], x₀, x₁, tolerancia, máx. iteraciones).
- **Fórmula o idea**: una línea con la fórmula de iteración (punto medio, secante, tangente, xₙ₊₁ = g(xₙ), etc.).
- **Salida**: raíz aproximada, número de iteraciones, error final; qué columnas tiene la tabla.
- **Función usada**: qué f(x) o g(x) está definida en `funciones/` y en qué archivo de interfaz se usa.

### 2.3 Componentes del código
- **`main.py`**: arranca la GUI (`interfaz.gui_principal.main_gui()`).
- **`metodos/`**: funciones puras que reciben f, intervalo o x₀, tolerancia, máx. iteraciones; devuelven lista de iteraciones y raíz (o mensaje de error).
- **`interfaz/`**: ventana principal con pestañas/botones; cada `app_*.py` corresponde a un método (entrada, tabla, gráficas, resultado).
- **`funciones/definiciones.py`**: implementación de cada f(x), f'(x), g(x) usada por los métodos y la GUI.
- **`utils/`**: parseo de números (tolerancia, límites), formato de salida y validaciones.

### 2.4 Diagrama o esquema (opcional pero útil)
- Esquema: **Usuario → GUI (interfaz) → Método (metodos/) + Función (funciones/) → Resultados → Tabla y gráficas**.

### 2.5 Dependencias
- Listar: Python 3.8+, tkinter, matplotlib, numpy y, si se usan, opencv-python y Pillow; indicar que se instalan con `pip install -r requirements.txt`.

### 2.6 Cómo probar
- Comando de tests: `python -m pytest tests/ -v`.
- Breve descripción: los tests comprueban que cada método devuelve una raíz dentro de la tolerancia en los casos definidos.

---

## Checklist rápido para la documentación

- [ ] Resumen del README (qué es, estructura, instalación, ejecución).
- [ ] Requisitos de sistema y dependencias (`requirements.txt`).
- [ ] Descripción del flujo general (usuario → GUI → método → resultados).
- [ ] Por cada método: entradas, fórmula, salidas, función f/g usada.
- [ ] Referencia a `main.py`, `metodos/`, `interfaz/`, `funciones/`, `utils/`.
- [ ] Instrucciones de tests.
- [ ] (Opcional) Diagrama de flujo o de componentes.
