import streamlit as st
import pandas as pd
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

# Configuración general de la página
st.set_page_config(
    page_title="Solucionador de Métodos Numéricos",
    page_icon="📘",
    layout="wide"
)

st.markdown("""
<style>
    /* Fondo general */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #111827 50%, #1e293b 100%);
        color: #f8fafc;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #020617 0%, #0f172a 100%);
        border-right: 1px solid #334155;
    }

    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 {
        color: #38bdf8;
    }

    /* Títulos */
    h1 {
        color: #38bdf8;
        font-size: 2.8rem !important;
        font-weight: 800 !important;
    }

    h2, h3 {
        color: #7dd3fc;
        font-weight: 700 !important;
    }

    /* Texto */
    p, li, label {
        color: #e5e7eb !important;
        font-size: 1rem;
    }

    /* Tarjetas */
    .card {
        background: rgba(15, 23, 42, 0.9);
        padding: 22px;
        border-radius: 18px;
        border: 1px solid #334155;
        box-shadow: 0 8px 25px rgba(0,0,0,0.35);
        margin-bottom: 20px;
    }

    .card-title {
        color: #38bdf8;
        font-size: 1.4rem;
        font-weight: bold;
        margin-bottom: 8px;
    }

    .card-text {
        color: #cbd5e1;
        font-size: 1rem;
    }

    /* Inputs */
    .stTextInput input,
    .stNumberInput input,
    .stTextArea textarea {
        background-color: #020617 !important;
        color: #f8fafc !important;
        border: 1px solid #475569 !important;
        border-radius: 10px !important;
    }

    /* Botones */
    .stButton > button {
        background: linear-gradient(90deg, #0284c7, #2563eb);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.65rem 1.2rem;
        font-weight: 700;
        transition: 0.3s;
        box-shadow: 0 5px 15px rgba(37, 99, 235, 0.35);
    }

    .stButton > button:hover {
        background: linear-gradient(90deg, #0369a1, #1d4ed8);
        transform: scale(1.03);
        color: white;
    }

    /* Tablas */
    div[data-testid="stDataFrame"] {
        border-radius: 15px;
        overflow: hidden;
        border: 1px solid #334155;
    }

    /* Alertas */
    .stAlert {
        border-radius: 14px;
    }

    /* Separadores */
    hr {
        border: 1px solid #334155;
    }
</style>
""", unsafe_allow_html=True)

# Historial temporal usando session_state
if "historial" not in st.session_state:
    st.session_state.historial = []

# Título principal
st.title("Solucionador de Métodos Numéricos")
st.write("Aplicación web en Python para resolver métodos numéricos paso a paso.")

# Menú lateral
st.sidebar.title("Menú principal")

metodo = st.sidebar.radio(
    "Seleccione un método:",
    [
        "Inicio",
        "Manual de uso",
        "Método de la Secante",
        "Método de Gauss-Seidel",
        "Método de Gauss-Jordan",
        "Historial temporal"
    ]
)

# Pantalla de inicio
if metodo == "Inicio":
    st.markdown("""
    <div class="card">
        <div class="card-title"> Proyecto de Recuperación - Métodos Numéricos</div>
        <div class="card-text">
            Aplicación web desarrollada en Python con Streamlit para resolver métodos numéricos
            mostrando el procedimiento paso a paso, tablas de iteraciones, matrices intermedias,
            errores aproximados y resultados finales.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Datos del proyecto")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="card">
            <div class="card-title">Universidad</div>
            <div class="card-text">
                Universidad Mariano Gálvez de Guatemala<br>
                Curso: Métodos Numéricos<br>
                Proyecto: Recuperación<br>
                Tecnología: Python + Streamlit
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <div class="card-title">Integrantes</div>
            <div class="card-text">
                - Eberson Chua 1790-24-8739<br>
                - Luis Escobar 1790 24 26001<br>
                - Noe Carrillo 1790-24-15624<br>
                - Ludwin Marroquin 1790-24-10429<br>
                
            
        </div>
        """, unsafe_allow_html=True)

    st.subheader("Métodos implementados")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
            <div class="card-title"> Secante</div>
            <div class="card-text">
                Encuentra raíces aproximadas de funciones no lineales usando dos valores iniciales.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <div class="card-title"> Gauss-Seidel</div>
            <div class="card-text">
                Resuelve sistemas de ecuaciones lineales mediante aproximaciones sucesivas.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
            <div class="card-title"> Gauss-Jordan</div>
            <div class="card-text">
                Resuelve sistemas lineales reduciendo una matriz aumentada por operaciones de fila.
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.info("Seleccione un método desde el menú lateral para comenzar.")



elif metodo == "Manual de uso":
    st.header("Manual de uso")

    st.markdown("""
    <div class="card">
        <div class="card-title">¿Cómo utilizar la aplicación?</div>
        <div class="card-text">
            Esta aplicación permite resolver métodos numéricos de forma interactiva.
            Para utilizarla correctamente, siga los pasos indicados.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("1. Seleccionar un método")
    st.write("""
    Desde el menú lateral izquierdo, seleccione el método que desea utilizar:
    
    - Método de la Secante
    - Método de Gauss-Seidel
    - Método de Gauss-Jordan
    """)

    st.subheader("2. Ingresar los datos")
    st.write("""
    Cada método tiene campos específicos para ingresar los datos necesarios.
    Es importante escribir los valores con el formato indicado en cada sección.
    """)

    st.subheader("3. Presionar el botón de calcular")
    st.write("""
    Después de ingresar los datos, presione el botón correspondiente para ejecutar el método.
    """)

    st.subheader("4. Revisar el procedimiento")
    st.write("""
    La aplicación mostrará tablas de iteraciones, errores aproximados, matrices intermedias
    o pasos de reducción, según el método seleccionado.
    """)

    st.subheader("5. Consultar el resultado final")
    st.write("""
    Al finalizar el cálculo, se mostrará la solución aproximada o exacta del problema.
    """)

    st.subheader("6. Historial temporal")
    st.write("""
    La aplicación guarda los cálculos realizados en un historial temporal.
    Este historial funciona únicamente mientras la aplicación está abierta y no utiliza base de datos.
    """)

    st.warning("Si se cierra la aplicación, el historial temporal se borra automáticamente.")

elif metodo == "Método de la Secante":
    st.header("Método de la Secante")

    st.write("""
    Este método sirve para encontrar raíces de ecuaciones no lineales usando dos valores iniciales.
    """)

    st.subheader("Fórmula del método")

    st.latex(r"""
    x_{i+1} = x_i - \frac{f(x_i)(x_i - x_{i-1})}{f(x_i) - f(x_{i-1})}
    """)

    st.write("""
    Donde:

    - xᵢ y xᵢ₋₁ son las aproximaciones anteriores.
    - f(xᵢ) y f(xᵢ₋₁) son las evaluaciones de la función.
    - xᵢ₊₁ es la nueva aproximación de la raíz.
    """)

    st.subheader("Ingreso de datos")

    funcion = st.text_input(
        "Ingrese la función f(x):",
        value="x**3 - x - 2",
        key="funcion_secante"
    )

    x0_texto = st.text_input(
        "Ingrese x0:",
        value="1",
        key="x0_secante_texto"
    )

    x1_texto = st.text_input(
        "Ingrese x1:",
        value="2",
        key="x1_secante_texto"
    )

    tolerancia_texto = st.text_input(
        "Ingrese la tolerancia:",
        value="0.0001",
        key="tol_secante_texto"
    )

    max_iteraciones_texto = st.text_input(
        "Número máximo de iteraciones:",
        value="20",
        key="max_secante_texto"
    )

    if st.button("Calcular Secante", key="btn_secante"):
        try:
            # Convertir datos de texto a número
            x0 = float(x0_texto.replace(",", "."))
            x1 = float(x1_texto.replace(",", "."))
            tolerancia = float(tolerancia_texto.replace(",", "."))
            max_iteraciones = int(max_iteraciones_texto)

            if tolerancia <= 0:
                st.error("La tolerancia debe ser mayor que 0.")
                st.stop()

            if max_iteraciones <= 0:
                st.error("El número máximo de iteraciones debe ser mayor que 0.")
                st.stop()

            # Preparar la función ingresada
            x = sp.Symbol("x")
            expresion = sp.sympify(funcion)
            f = sp.lambdify(x, expresion, "numpy")

            iteraciones = []
            pasos = []

            error = None
            raiz = None

            x0_inicial = x0
            x1_inicial = x1

            # Proceso del método de la Secante
            for i in range(1, max_iteraciones + 1):
                fx0 = f(x0)
                fx1 = f(x1)

                if fx1 - fx0 == 0:
                    st.error("Error: división por cero. f(x1) - f(x0) es igual a 0.")
                    st.stop()

                x2 = x1 - fx1 * (x1 - x0) / (fx1 - fx0)

                if x2 != 0:
                    error = abs((x2 - x1) / x2)
                else:
                    error = abs(x2 - x1)

                iteraciones.append({
                    "Iteración": i,
                    "x0": x0,
                    "x1": x1,
                    "f(x0)": fx0,
                    "f(x1)": fx1,
                    "x nuevo": x2,
                    "Error": error
                })

                pasos.append({
                    "Iteración": i,
                    "x0": x0,
                    "x1": x1,
                    "fx0": fx0,
                    "fx1": fx1,
                    "x2": x2,
                    "error": error
                })

                raiz = x2

                if error < tolerancia:
                    break

                x0 = x1
                x1 = x2

            # Tabla de iteraciones
            df = pd.DataFrame(iteraciones)
            df = df.round(6)

            st.subheader("Tabla de iteraciones")
            st.dataframe(df, use_container_width=True)

            # Procedimiento paso a paso
            st.subheader("Procedimiento paso a paso")

            for paso in pasos:
                st.markdown(f"### Iteración {paso['Iteración']}")

                st.write("**1. Valores iniciales de la iteración:**")
                st.write(f"x0 = {paso['x0']:.6f}")
                st.write(f"x1 = {paso['x1']:.6f}")

                st.write("**2. Evaluación de la función:**")
                st.write(f"f(x0) = f({paso['x0']:.6f}) = {paso['fx0']:.6f}")
                st.write(f"f(x1) = f({paso['x1']:.6f}) = {paso['fx1']:.6f}")

                st.write("**3. Sustitución en la fórmula:**")

                st.latex(r"""
                x_{i+1} = x_i - \frac{f(x_i)(x_i - x_{i-1})}{f(x_i) - f(x_{i-1})}
                """)

                st.write(
                    f"x nuevo = {paso['x1']:.6f} - "
                    f"({paso['fx1']:.6f}) * ({paso['x1']:.6f} - {paso['x0']:.6f}) "
                    f"/ ({paso['fx1']:.6f} - {paso['fx0']:.6f})"
                )

                st.write("**4. Nueva aproximación:**")
                st.success(f"x nuevo = {paso['x2']:.6f}")

                st.write("**5. Error aproximado:**")
                st.write(f"Error = {paso['error']:.6f}")

                st.divider()

            # Resultado final
            st.subheader("Resultado final")
            st.success(f"La raíz aproximada es: {raiz:.6f}")
            st.write(f"Error aproximado final: {error:.6f}")
            st.write(f"Iteraciones realizadas: {len(iteraciones)}")

            # Guardar en historial temporal
            st.session_state.historial.append({
                "Método": "Secante",
                "Datos": f"f(x)={funcion}, x0={x0_inicial}, x1={x1_inicial}, tolerancia={tolerancia}",
                "Resultado": f"Raíz aproximada: {raiz:.6f}"
            })

            # Gráfica de la función
            st.subheader("Gráfica de la función")

            valores_x = np.linspace(float(raiz) - 5, float(raiz) + 5, 400)
            valores_y = f(valores_x)

            fig, ax = plt.subplots()
            ax.plot(valores_x, valores_y, label=f"f(x) = {funcion}")
            ax.axhline(0, linestyle="--")
            ax.axvline(float(raiz), linestyle="--", label="Raíz aproximada")
            ax.scatter(float(raiz), 0)

            ax.set_xlabel("x")
            ax.set_ylabel("f(x)")
            ax.set_title("Gráfica del Método de la Secante")
            ax.legend()
            ax.grid(True)

            st.pyplot(fig)

        except ValueError:
            st.error("Revise los valores ingresados. Use números válidos.")
            st.write("Ejemplos:")
            st.code("x0 = 1\nx1 = 2\ntolerancia = 0.0001\niteraciones = 20")

        except Exception as e:
            st.error("Ocurrió un error. Revise que la función esté escrita correctamente.")
            st.write("Ejemplos de funciones válidas:")
            st.code("""
x**2 - 2*x - 5
x**3 - x - 2
exp(-x) - x
cos(x) - x
sin(x) - 0.5
""")
            st.write("Detalle del error:")
            st.code(e)

# Módulo Gauss-Seidel
elif metodo == "Método de Gauss-Seidel":
    st.header("Método de Gauss-Seidel")

    st.write("""
    Este método sirve para resolver sistemas de ecuaciones lineales de forma iterativa.
    Utiliza los valores más recientes calculados en cada iteración.
    """)

    st.subheader("Fórmula del método")

    st.latex(r"""
    x_i^{(k+1)} =
    \frac{b_i - \sum_{j=1}^{i-1} a_{ij}x_j^{(k+1)}
    - \sum_{j=i+1}^{n} a_{ij}x_j^{(k)}}{a_{ii}}
    """)

    st.write("""
    Donde:

    - xᵢ es la incógnita que se está calculando.
    - bᵢ es el término independiente.
    - aᵢᵢ es el coeficiente de la diagonal principal.
    - Se usan los valores más recientes disponibles en cada iteración.
    """)

    st.subheader("Ingreso de datos")

    matriz = st.text_area(
        "Ingrese la matriz de coeficientes A:",
        value="4 1 2\n3 5 1\n1 1 3",
        key="matriz_gs"
    )

    vector_b = st.text_input(
        "Ingrese el vector de términos independientes b:",
        value="4 7 3",
        key="b_gs"
    )

    vector_inicial = st.text_input(
        "Ingrese el vector inicial:",
        value="0 0 0",
        key="x_ini_gs"
    )

    tolerancia_texto = st.text_input(
        "Ingrese la tolerancia:",
        value="0.0001",
        key="tol_gs_texto"
    )

    max_iteraciones_texto = st.text_input(
        "Número máximo de iteraciones:",
        value="20",
        key="max_gs_texto"
    )

    if st.button("Calcular Gauss-Seidel", key="btn_gauss_seidel"):
        try:
            tolerancia = float(tolerancia_texto.replace(",", "."))
            max_iteraciones = int(max_iteraciones_texto)

            if tolerancia <= 0:
                st.error("La tolerancia debe ser mayor que 0.")
                st.stop()

            if max_iteraciones <= 0:
                st.error("El número máximo de iteraciones debe ser mayor que 0.")
                st.stop()

            A = []
            for fila in matriz.strip().split("\n"):
                A.append([float(valor) for valor in fila.split()])

            A = np.array(A, dtype=float)
            b = np.array([float(valor) for valor in vector_b.split()], dtype=float)
            x = np.array([float(valor) for valor in vector_inicial.split()], dtype=float)

            n = len(b)

            if A.shape[0] != A.shape[1]:
                st.error("La matriz A debe ser cuadrada.")
                st.stop()

            if A.shape[0] != len(b):
                st.error("El tamaño de la matriz A no coincide con el vector b.")
                st.stop()

            if len(x) != len(b):
                st.error("El tamaño del vector inicial no coincide con el sistema.")
                st.stop()

            diagonal_dominante = True

            for i in range(n):
                suma_fila = sum(abs(A[i][j]) for j in range(n) if j != i)

                if abs(A[i][i]) < suma_fila:
                    diagonal_dominante = False

            if diagonal_dominante:
                st.success("La matriz es diagonalmente dominante. La convergencia es más probable.")
            else:
                st.warning("La matriz no es diagonalmente dominante. El método podría no converger.")

            iteraciones = []
            errores = []
            pasos = []

            for k in range(1, max_iteraciones + 1):
                x_anterior = x.copy()
                calculos_iteracion = []

                for i in range(n):
                    suma1 = sum(A[i][j] * x[j] for j in range(i))
                    suma2 = sum(A[i][j] * x_anterior[j] for j in range(i + 1, n))

                    if A[i][i] == 0:
                        st.error("Error: hay un cero en la diagonal principal. No se puede dividir entre cero.")
                        st.stop()

                    valor_anterior = x[i]
                    x[i] = (b[i] - suma1 - suma2) / A[i][i]

                    calculos_iteracion.append({
                        "incognita": f"x{i + 1}",
                        "fila": i + 1,
                        "bi": b[i],
                        "aii": A[i][i],
                        "suma1": suma1,
                        "suma2": suma2,
                        "valor_anterior": valor_anterior,
                        "valor_nuevo": x[i]
                    })

                error = np.linalg.norm(x - x_anterior, ord=np.inf)
                errores.append(error)

                fila_iteracion = {
                    "Iteración": k,
                    "Error": error
                }

                for i in range(n):
                    fila_iteracion[f"x{i + 1}"] = x[i]

                iteraciones.append(fila_iteracion)

                pasos.append({
                    "Iteración": k,
                    "x_anterior": x_anterior.copy(),
                    "x_nuevo": x.copy(),
                    "calculos": calculos_iteracion,
                    "error": error
                })

                if error < tolerancia:
                    break

            df = pd.DataFrame(iteraciones)
            df = df.round(6)

            st.subheader("Tabla de iteraciones")
            st.dataframe(df, use_container_width=True)

            st.subheader("Procedimiento paso a paso")

            for paso in pasos:
                st.markdown(f"### Iteración {paso['Iteración']}")

                st.write("**1. Vector anterior:**")

                vector_anterior_texto = ", ".join([
                    f"x{i + 1} = {paso['x_anterior'][i]:.6f}" for i in range(n)
                ])

                st.write(vector_anterior_texto)

                st.write("**2. Cálculo de cada incógnita:**")

                for calculo in paso["calculos"]:
                    st.write(f"**{calculo['incognita']} usando la fila {calculo['fila']}:**")

                    st.write(
                        f"{calculo['incognita']} = "
                        f"({calculo['bi']:.6f} - ({calculo['suma1']:.6f}) - ({calculo['suma2']:.6f})) "
                        f"/ {calculo['aii']:.6f}"
                    )

                    st.success(f"{calculo['incognita']} = {calculo['valor_nuevo']:.6f}")

                st.write("**3. Vector nuevo:**")

                vector_nuevo_texto = ", ".join([
                    f"x{i + 1} = {paso['x_nuevo'][i]:.6f}" for i in range(n)
                ])

                st.write(vector_nuevo_texto)

                st.write("**4. Error aproximado de la iteración:**")
                st.write(f"Error = {paso['error']:.6f}")

                st.divider()

            st.subheader("Resultado final")

            for i in range(n):
                st.success(f"x{i + 1} = {x[i]:.6f}")

            st.write(f"Error aproximado final: {errores[-1]:.6f}")
            st.write(f"Iteraciones realizadas: {len(iteraciones)}")

            resultado_texto = ", ".join([f"x{i + 1}={x[i]:.6f}" for i in range(n)])

            st.session_state.historial.append({
                "Método": "Gauss-Seidel",
                "Datos": f"A={matriz}, b={vector_b}, vector inicial={vector_inicial}, tolerancia={tolerancia}",
                "Resultado": resultado_texto
            })

            st.subheader("Gráfica de evolución del error")

            fig, ax = plt.subplots()
            ax.plot(range(1, len(errores) + 1), errores, marker="o")
            ax.set_xlabel("Iteración")
            ax.set_ylabel("Error")
            ax.set_title("Evolución del error - Gauss-Seidel")
            ax.grid(True)

            st.pyplot(fig)

        except ValueError:
            st.error("Revise los valores ingresados. Use números válidos y separados por espacios.")
            st.write("Ejemplo de matriz:")
            st.code("4 1 2\n3 5 1\n1 1 3")
            st.write("Ejemplo de vector b:")
            st.code("4 7 3")
            st.write("Ejemplo de vector inicial:")
            st.code("0 0 0")
            st.write("Ejemplo de tolerancia:")
            st.code("0.0001")

        except Exception as e:
            st.error("Ocurrió un error. Revise que los datos estén escritos correctamente.")
            st.write("Detalle del error:")
            st.code(e)

# Módulo Gauss-Jordan
elif metodo == "Método de Gauss-Jordan":
    st.header("Método de Gauss-Jordan")

    st.write("""
    Este método transforma una matriz aumentada hasta obtener la solución del sistema.
    Se aplican operaciones elementales de fila hasta llegar a una matriz reducida.
    """)

    st.subheader("Operaciones elementales utilizadas")

    st.write("""
    El método de Gauss-Jordan utiliza operaciones elementales de fila para convertir
    la matriz aumentada en una matriz reducida.
    """)

    st.latex(r"""
    F_i \leftarrow \frac{F_i}{pivote}
    """)

    st.latex(r"""
    F_j \leftarrow F_j - factor \cdot F_i
    """)

    st.write("""
    Donde:

    - Fᵢ representa la fila del pivote.
    - Fⱼ representa otra fila de la matriz.
    - El pivote se convierte en 1.
    - Los demás valores de la columna del pivote se convierten en 0.
    """)

    st.subheader("Ingreso de datos")

    matriz_aumentada = st.text_area(
        "Ingrese la matriz aumentada:",
        value="2 1 -1 8\n-3 -1 2 -11\n-2 1 2 -3",
        key="matriz_gj"
    )

    if st.button("Calcular Gauss-Jordan"):
        try:
            matriz = []
            for fila in matriz_aumentada.strip().split("\n"):
                matriz.append([float(valor) for valor in fila.split()])

            A = np.array(matriz, dtype=float)

            filas, columnas = A.shape

            if columnas != filas + 1:
                st.error("La matriz aumentada debe tener una columna más que el número de filas.")
                st.stop()

            pasos = []

            st.subheader("Matriz inicial")
            st.dataframe(pd.DataFrame(A.round(6)), use_container_width=True)

            for i in range(filas):
                if A[i][i] == 0:
                    fila_cambio = None

                    for k in range(i + 1, filas):
                        if A[k][i] != 0:
                            fila_cambio = k
                            break

                    if fila_cambio is not None:
                        A[[i, fila_cambio]] = A[[fila_cambio, i]]

                        pasos.append({
                            "operacion": f"Intercambio F{i + 1} ↔ F{fila_cambio + 1}",
                            "matriz": A.copy()
                        })
                    else:
                        st.error("No se puede continuar porque hay un pivote cero y no existe fila para intercambiar.")
                        st.stop()

                pivote = A[i][i]

                if pivote == 0:
                    st.error("Error: pivote cero. No se puede dividir entre cero.")
                    st.stop()

                A[i] = A[i] / pivote

                pasos.append({
                    "operacion": f"F{i + 1} = F{i + 1} / {pivote:.6f}",
                    "matriz": A.copy()
                })

                for j in range(filas):
                    if j != i:
                        factor = A[j][i]

                        if factor != 0:
                            A[j] = A[j] - factor * A[i]

                            pasos.append({
                                "operacion": f"F{j + 1} = F{j + 1} - ({factor:.6f})F{i + 1}",
                                "matriz": A.copy()
                            })

            st.subheader("Procedimiento paso a paso")

            for numero, paso in enumerate(pasos, start=1):
                st.write(f"**Paso {numero}: {paso['operacion']}**")
                st.dataframe(
                    pd.DataFrame(paso["matriz"].round(6)),
                    use_container_width=True
                )

            soluciones = A[:, -1]

            st.subheader("Resultado final")

            for i in range(filas):
                st.success(f"x{i + 1} = {soluciones[i]:.6f}")

            st.subheader("Matriz reducida final")
            st.dataframe(pd.DataFrame(A.round(6)), use_container_width=True)

            resultado_texto = ", ".join([f"x{i + 1}={soluciones[i]:.6f}" for i in range(filas)])

            st.session_state.historial.append({
                "Método": "Gauss-Jordan",
                "Datos": matriz_aumentada,
                "Resultado": resultado_texto
            })

        except Exception as e:
            st.error("Ocurrió un error. Revise que la matriz esté escrita correctamente.")
            st.write("Detalle del error:")
            st.code(e)

# Historial temporal
elif metodo == "Historial temporal":
    st.header("Historial temporal de cálculos")

    st.write("""
    Este historial se guarda únicamente mientras la aplicación está abierta.
    No usa base de datos.
    """)

    if len(st.session_state.historial) == 0:
        st.info("Todavía no hay cálculos en el historial.")
    else:
        df_historial = pd.DataFrame(st.session_state.historial)

        # Hacer que el índice empiece desde 1
        df_historial.index = df_historial.index + 1
        df_historial.index.name = "No."

        st.dataframe(df_historial, use_container_width=True)

        if st.button("Limpiar historial"):
            st.session_state.historial = []
            st.success("Historial limpiado correctamente.")