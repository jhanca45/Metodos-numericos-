# Método de Gauss-Seidel

## Descripción

El Método de Gauss-Seidel es un método iterativo utilizado para resolver sistemas de ecuaciones lineales. Cada variable se actualiza utilizando los valores calculados más recientes, lo que acelera la convergencia de la solución.

## Objetivo

Resolver sistemas de ecuaciones lineales mediante aproximaciones sucesivas hasta alcanzar una tolerancia establecida.

## Datos de Entrada

- Matriz de coeficientes
- Vector de términos independientes
- Vector inicial
- Tolerancia
- Número máximo de iteraciones

## Resultados

La aplicación muestra:

- Tabla de iteraciones
- Valores aproximados de las incógnitas
- Error por iteración
- Solución final
- Gráfica de convergencia

## Tecnologías Utilizadas

- Python
- Streamlit
- NumPy
- Pandas
- Matplotlib

## Ejecución

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Conclusión

El Método de Gauss-Seidel permite resolver sistemas lineales de forma eficiente mediante procesos iterativos y es ampliamente utilizado en problemas de ingeniería y ciencias.