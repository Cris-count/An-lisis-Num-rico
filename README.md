# Proyecto Métodos Numéricos

Aplicación con interfaz gráfica en Python para resolver ecuaciones no lineales mediante métodos numéricos de búsqueda de raíces.

El programa permite observar el proceso iterativo, analizar el error de aproximación y comparar el comportamiento de distintos algoritmos utilizados en el análisis numérico.

## 🎯 Objetivo

Desarrollar una aplicación interactiva que permita experimentar con diferentes métodos numéricos de búsqueda de raíces, mostrando:

- iteraciones del método
- convergencia del algoritmo
- error de aproximación
- representación gráfica de la función

Esto facilita la comprensión del comportamiento matemático de cada método.

## 🧠 Métodos implementados

El sistema incluye los siguientes métodos numéricos:

### 1️⃣ Bisección

Aplicado al problema del factor de carga óptimo en caché.

`f(λ) = T'(λ) = 0`

### 2️⃣ Bisección y Falsa Posición

Comparación entre ambos métodos utilizando la función:

`f(x) = x³ - 6x² + 11x - 6.5`

### 3️⃣ Punto Fijo

Transformación de la ecuación en la forma `x = g(x)` usando la función:

`g(x) = 0.5·cos(x) + 1.5`

### 4️⃣ Newton-Raphson

Aplicado al problema de concurrencia computacional:

`T(n) = n³ - 8n² + 20n - 16`

Incluye comparación con el método de la Secante.

### 5️⃣ Secante

Aplicado al problema de escalabilidad de sistemas:

`P(x) = x·e^(-x/2) - 0.3`

## 🖥️ Estructura del proyecto

```
proyecto_metodos_numericos/
│
├── metodos/           # Algoritmos de los métodos numéricos
├── interfaz/          # Interfaz gráfica (GUI)
├── funciones/         # Definición de funciones matemáticas
├── utils/             # Validaciones y utilidades
├── tests/             # Pruebas unitarias
├── main.py            # Punto de entrada del programa
├── requirements.txt   # Dependencias del proyecto
└── README.md          # Documentación del proyecto
```

## ⚙️ Requisitos del sistema

Para ejecutar el proyecto se requiere:

- Python 3.8 o superior
- tkinter (incluido con Python)
- numpy
- matplotlib

Dependencias instaladas mediante `requirements.txt`.

## 📦 Instalación

1. Clonar o descargar el proyecto.
2. Abrir una terminal en la carpeta del proyecto.
3. Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## ▶️ Ejecución

Desde la carpeta principal del proyecto ejecutar:

```bash
python main.py
```

Se abrirá la interfaz principal de la aplicación.

## 🧩 Uso del programa

Al iniciar el programa se muestra una ventana principal con los métodos disponibles.

El usuario puede:

- Seleccionar el método numérico.
- Introducir los parámetros requeridos:
  - intervalos
  - valores iniciales
  - tolerancia
  - número máximo de iteraciones
- Ejecutar el método.

El sistema mostrará automáticamente:

- tabla de iteraciones
- aproximación de la raíz
- error obtenido
- gráfica de la función

Esto permite analizar el proceso de convergencia del método numérico.

## 🧪 Pruebas del sistema

El proyecto incluye pruebas unitarias para validar el comportamiento de los métodos.

Para ejecutar los tests:

```bash
python -m pytest tests/ -v
```

## 👨‍💻 Autores

Proyecto desarrollado por:

- **Nicolás Céspedes Díaz**
- **Ingrid Montoya Wartski**
- **Cristian Andrés Rojas Vargas**

Facultad de Ingeniería — Ingeniería de Software  
Armenia – Quindío  
2026
