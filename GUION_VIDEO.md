# Guion para video — Proyecto Métodos Numéricos

**Duración sugerida:** 15–25 minutos  
**Estructura:** Ejecución de cada ejercicio → Explicación de resultados → Comparación entre métodos

---

## 1. INTRODUCCIÓN (1–2 min)

**[Pantalla: ventana principal de la aplicación]**

- "En este video vamos a usar la aplicación de Métodos Numéricos para resolver ecuaciones no lineales."
- "La aplicación incluye cinco métodos: Bisección, Falsa Posición, Punto Fijo, Newton-Raphson y Secante."
- "Vamos a ejecutar cada ejercicio, explicar los resultados y al final comparar los métodos."
- Mostrar brevemente la ventana principal: pestañas o botones para cada método.

---

## 2. EJECUCIÓN Y EXPLICACIÓN POR EJERCICIO

### 2.1 Ejercicio 1 — Bisección (factor de carga óptimo en caché)

**Ejecución**

- Abrir la pestaña o ventana **Bisección**.
- Indicar la función: **f(λ) = 1.6λ − 3.2 + 1/(λ+1) = 0** (derivada del tiempo de búsqueda en caché).
- Parámetros por defecto: **a = 0.5**, **b = 2.5**, **tolerancia = 1e-6**, **máx. iteraciones = 100**.
- Pulsar **Calcular**.
- Señalar la **tabla de iteraciones**: columnas n, a, b, c, f(c), Error abs., Error rel.
- Señalar las **gráficas**: función T(λ) y/o f(λ), y cómo el intervalo [a,b] se va reduciendo.

**Explicación de resultados**

- "La raíz λ* es el factor de carga óptimo: donde la derivada T'(λ) se anula."
- Comentar el **valor aproximado** que muestra el programa (ej. λ* ≈ …).
- Explicar que en cada iteración se toma el **punto medio** c = (a+b)/2 y se elige el subintervalo donde cambia el signo.
- Destacar que el **error absoluto** disminuye de forma sistemática y que el método **siempre converge** si hay cambio de signo en [a,b].

---

### 2.2 Ejercicio 2 — Bisección y Falsa Posición (mismo polinomio)

**Ejecución**

- Abrir **Falsa Posición**.
- Función: **f(x) = x³ − 6x² + 11x − 6.5 = 0**.
- Ingresar un intervalo con cambio de signo, por ejemplo **a = 2**, **b = 4** (o el que use la app por defecto).
- Tolerancia **1e-6**, máx. iteraciones **100**.
- Pulsar **Calcular**.
- Mostrar la tabla (a, b, c, f(c), errores) y la gráfica.

**Explicación de resultados**

- "Aquí buscamos una raíz del polinomio cúbico."
- En **Falsa Posición**, c no es el punto medio sino la **intersección de la recta secante** (entre (a,f(a)) y (b,f(b))) con el eje x.
- Comentar la **raíz aproximada** y el **número de iteraciones**.
- Mencionar que Falsa Posición suele converger en **menos iteraciones** que Bisección en muchos casos, pero a veces puede **estancarse** en un extremo si un valor de f es muy pequeño.

**Comparación rápida (mismo problema)**

- Si es posible, ejecutar **Bisección** con la misma f(x) e intervalo y comparar en pantalla:
  - Número de iteraciones: Bisección vs Falsa Posición.
  - Misma raíz aproximada; diferencia en la **velocidad** de convergencia.

---

### 2.3 Ejercicio 3 — Punto Fijo (crecimiento de base de datos)

**Ejecución**

- Abrir **Punto Fijo**.
- Ecuación en forma **x = g(x)** con **g(x) = 0.5·cos(x) + 1.5**.
- Ingresar **aproximación inicial** x₀ (ej. 1.0 o 1.5).
- Tolerancia **1e-6**, máx. iteraciones **100**.
- Pulsar **Calcular**.
- Mostrar la tabla: n, xₙ, g(xₙ), error.

**Explicación de resultados**

- "El punto fijo x* cumple x* = g(x*); aquí modela un equilibrio en el crecimiento de la base de datos."
- La iteración es **xₙ₊₁ = g(xₙ)**.
- Comentar la **solución aproximada** y el **número de iteraciones**.
- Explicar que la convergencia depende de que **|g'(x)| < 1** cerca del punto fijo; aquí g'(x) = −0.5·sin(x), por lo que en [0, π] la condición se cumple y el método converge.

---

### 2.4 Ejercicio 4 — Newton-Raphson (concurrencia)

**Ejecución**

- Abrir **Newton-Raphson**.
- Función: **T(n) = n³ − 8n² + 20n − 16 = 0** (problema de concurrencia).
- Elegir **valor inicial n₀** (ej. 3.0 con el radiobutton o campo de texto).
- Tolerancia **1e-10**, máx. iteraciones **100**.
- Pulsar **Calcular**.
- Mostrar la tabla: n, xₙ, f(xₙ), f'(xₙ), error, y la gráfica con la función y las tangentes.

**Explicación de resultados**

- "Newton-Raphson usa la **tangente** en cada punto: xₙ₊₁ = xₙ − f(xₙ)/f'(xₙ)."
- Comentar la **raíz aproximada** (ej. n ≈ 2 para una de las raíces) y que en pocas iteraciones se alcanza una precisión muy alta.
- Destacar **convergencia cuadrática**: el error se reduce muy rápido cerca de la raíz.
- Opcional: usar **"Comparar todos n₀"** (1, 2, 3, 5) para mostrar que según el valor inicial se puede llegar a **distintas raíces** o que con mal x₀ el método puede divergir.

---

### 2.5 Ejercicio 5 — Secante (escalabilidad)

**Ejecución**

- Abrir **Secante** (o desde Newton si hay botón "Newton vs Secante").
- Función: **P(x) = x·e^(-x/2) − 0.3 = 0** (escalabilidad).
- Ingresar **dos aproximaciones iniciales** x₀ y x₁ (ej. 0.5 y 1.5).
- Tolerancia **1e-6**, máx. iteraciones **100**.
- Pulsar **Calcular**.
- Mostrar la tabla: xₙ₋₁, xₙ, xₙ₊₁, f(xₙ), error, y la gráfica.

**Explicación de resultados**

- "La Secante **no usa la derivada**; aproxima f' con la recta que pasa por (xₙ₋₁, f(xₙ₋₁)) y (xₙ, f(xₙ))."
- Fórmula: **xₙ₊₁ = xₙ − f(xₙ)(xₙ − xₙ₋₁)/(f(xₙ) − f(xₙ₋₁))**.
- Comentar la **raíz aproximada** y el **número de iteraciones**.
- Mencionar que la convergencia es **superlineal** (más rápida que lineal, en general un poco más lenta que Newton pero sin necesidad de f').

---

## 3. COMPARACIÓN ENTRE MÉTODOS (3–5 min)

**[Pantalla: resumen en tabla o diapositiva]**

### 3.1 Velocidad de convergencia

- **Newton-Raphson**: menos iteraciones, convergencia **cuadrática**; requiere buena x₀ y derivada.
- **Secante**: también pocas iteraciones, **superlineal**; no necesita f'(x), sí dos puntos iniciales.
- **Bisección y Falsa Posición**: **lineal**; más iteraciones para la misma tolerancia, pero muy estables.
- **Punto Fijo**: depende de g(x); si |g'| < 1, convergencia lineal típicamente.

### 3.2 Robustez y garantía de convergencia

- **Bisección y Falsa Posición**: si existe [a,b] con f(a)·f(b) < 0, **convergencia garantizada**; los más robustos.
- **Newton y Secante**: **sensibles a la condición inicial**; pueden divergir o ir a otra raíz.
- **Punto Fijo**: converge solo si la forma x = g(x) es adecuada (contractividad de g).

### 3.3 Requisitos de información

| Método           | Necesita intervalo [a,b] | Necesita f'(x) | Aproximaciones iniciales |
|------------------|---------------------------|----------------|---------------------------|
| Bisección        | Sí                        | No             | a, b                      |
| Falsa Posición   | Sí                        | No             | a, b                      |
| Punto Fijo       | No                        | No (solo g)    | x₀                        |
| Newton-Raphson   | No                        | Sí             | x₀                        |
| Secante          | No                        | No             | x₀, x₁                    |

### 3.4 Cuándo usar cada uno

- **Intervalo con cambio de signo y prioridad en seguridad** → Bisección o Falsa Posición.
- **Buena aproximación inicial y derivada disponible** → Newton-Raphson.
- **Sin derivada o costosa** → Secante.
- **Problema modelado como punto fijo (x = g(x))** → Punto Fijo, verificando |g'| < 1.

---

## 4. CIERRE (1 min)

- Resumir: "Hemos ejecutado cada ejercicio, explicado los resultados y comparado los cinco métodos."
- Mencionar que la aplicación permite **exportar tablas a CSV** y ver **gráficas** para analizar el comportamiento.
- Despedida y sugerencia de ajustar tolerancia y datos iniciales para experimentar.

---

## Notas para el presentador

- **Capturas**: hacer capturas de la tabla y gráfica en al menos un caso por método para el informe o diapositivas.
- **Valores concretos**: al grabar, anotar los valores que salgan (raíz, nº de iteraciones) para decirlos en voz alta y que coincidan con lo que se ve en pantalla.
- **Tiempo**: si el video debe ser más corto, reducir a un ejemplo por método y dejar la comparación en una sola tabla o diapositiva.
