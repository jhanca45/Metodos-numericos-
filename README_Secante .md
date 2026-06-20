# Método de la Secante

## Descripción

El Método de la Secante es un método numérico utilizado para encontrar raíces de ecuaciones no lineales. Utiliza dos aproximaciones iniciales para calcular una nueva aproximación de la raíz sin necesidad de derivadas.

## Objetivo

Encontrar la raíz de una función matemática mediante iteraciones sucesivas utilizando el método de la secante.

## Fórmula

x(n+1) = x(n) - [f(x(n)) * (x(n) - x(n-1))] / [f(x(n)) - f(x(n-1))]

## Datos de Entrada

El usuario debe ingresar:

- Función f(x)
- Valor inicial x0
- Valor inicial x1
- Tolerancia
- Número máximo de iteraciones

## Resultados

La aplicación muestra:

- Tabla de iteraciones
- Error aproximado
- Raíz encontrada
- Evaluaciones de la función
- Gráfica de la función

## Tecnologías Utilizadas

- Python
- Streamlit
- NumPy
- SymPy
- Pandas
- Matplotlib

## Ejecución

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Ejecutar la aplicación:

```bash
streamlit run app.py
```

## Conclusión

El Método de la Secante permite aproximar raíces de ecuaciones de manera eficiente sin requerir el cálculo de derivadas, facilitando la resolución de problemas numéricos.