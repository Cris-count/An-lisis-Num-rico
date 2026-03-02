# Proyecto Métodos Numéricos

Aplicación con interfaz gráfica para resolver ecuaciones no lineales usando métodos numéricos de búsqueda de raíces.

## Estructura del proyecto

```
proyecto_metodos_numericos/
├── metodos/           # Algoritmos puros (bisección, falsa posición, punto fijo, Newton, secante)
├── interfaz/          # GUI: ventana principal y ventanas por método
├── funciones/         # Definiciones de funciones f(x), g(x), T(λ), etc. por problema
├── utils/             # Validaciones y formato de números
├── tests/             # Pruebas unitarias
├── main.py            # Punto de entrada
├── requirements.txt
└── README.md
```

## Requisitos

- Python 3.8+
- tkinter (incluido con Python)
- matplotlib
- numpy

## Instalación

```bash
cd proyecto_metodos_numericos
pip install -r requirements.txt
```

## Ejecución

Desde la carpeta `proyecto_metodos_numericos`:

```bash
python main.py
```

Se abrirá la ventana principal con botones para cada método. Cada botón abre una ventana independiente con el método seleccionado.

## Métodos incluidos

- **Bisección**: factor de carga óptimo en caché (f(λ) = T'(λ) = 0).
- **Bisección y Falsa Posición**: comparación sobre f(x) = x³ - 6x² + 11x - 6.5.
- **Punto Fijo**: x = g(x) = 0.5·cos(x) + 1.5 (crecimiento de base de datos).
- **Newton-Raphson**: T(n) = n³ - 8n² + 20n - 16 = 0 (concurrencia); incluye comparación con Secante.
- **Secante**: P(x) = x·e^(-x/2) - 0.3 = 0 (escalabilidad); incluye comparación con Newton-Raphson.

## Tests

```bash
python -m pytest tests/ -v
```
