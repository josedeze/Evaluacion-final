# Telco Customer Churn – Análisis Exploratorio de Datos (EDA)

Aplicación web desarrollada en Streamlit que permite realizar un Análisis Exploratorio de Datos (EDA) sobre el dataset TelcoCustomerChurn, con el objetivo de identificar patrones asociados a la fuga de clientes (Churn).
Este proyecto forma parte del Caso de Estudio N°2 de la Especialización en Python for Analytics y busca aplicar de manera integrada conceptos de análisis de datos, programación en Python y visualización interactiva mediante una aplicación analítica.

---

## Tecnologías utilizadas

- Python 3
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- Git
- GitHub

---

## Estructura del proyecto

El proyecto está compuesto por los siguientes archivos principales:

- `app.py` → contiene toda la lógica del análisis y la interfaz interactiva en Streamlit
- `requirements.txt` → contiene las librerías necesarias para ejecutar la aplicación
- `TelcoCustomerChurn.csv` → dataset utilizado para el análisis
- `README.md` → documentación del proyecto

---

## Funcionalidades

La aplicación cuenta con un menú lateral que permite navegar entre las siguientes secciones:

### Home

Presenta la información general del proyecto, incluyendo:

- objetivo del análisis
- datos del autor
- descripción del dataset
- tecnologías utilizadas
  <img width="1784" height="787" alt="image" src="https://github.com/user-attachments/assets/dced6a63-5889-4128-a0e7-92489975661e" />

---

### Carga del Dataset

Permite cargar el archivo `TelcoCustomerChurn.csv` utilizando el widget:

- `st.file_uploader()`

Funcionalidades:

- validación de carga del archivo
- vista previa del dataset
- visualización de dimensiones (filas y columnas)
  <img width="955" height="505" alt="image" src="https://github.com/user-attachments/assets/3fe20fd0-f5fb-405f-b063-77483510bf3f" />


---

## Análisis Exploratorio de Datos (EDA)

El núcleo del proyecto consiste en una serie de análisis exploratorios organizados en diferentes secciones.
<img width="1392" height="705" alt="image" src="https://github.com/user-attachments/assets/4daf2501-f340-4995-826a-d11766678279" />

---

### 1. Información general del dataset

Se analiza la estructura del dataset utilizando:

- `.info()`
- tipos de datos
- conteo de valores nulos

---

### 2. Clasificación de variables

Se identifican:

- variables numéricas
- variables categóricas

utilizando funciones personalizadas.

---

### 3. Estadísticas descriptivas

Se analizan métricas estadísticas como:

- media
- mediana
- moda
- desviación estándar

utilizando `.describe()`.

---

### 4. Análisis de valores faltantes

Se realiza un análisis de valores nulos dentro del dataset mostrando:

- conteo de valores faltantes
- visualización gráfica de los mismos

---

### 5. Distribución de variables numéricas

Se analizan variables numéricas mediante:

- histogramas
- curvas de distribución

usando Matplotlib y Seaborn.

---

### 6. Análisis de variables categóricas

Se analizan variables categóricas mediante:

- conteos
- proporciones
- gráficos de barras

---

### 7. Análisis bivariado (Numérico vs Churn)

Se analiza la relación entre variables numéricas y churn.

Ejemplos:

- `MonthlyCharges vs Churn`
- `tenure vs Churn`

---

### 8. Análisis bivariado (Categórico vs Churn)

Se analiza la relación entre variables categóricas y churn.

Ejemplos:

- `Contract vs Churn`
- `InternetService vs Churn`

---

### 9. Análisis dinámico interactivo

El usuario puede seleccionar variables para explorar relaciones dentro del dataset utilizando widgets como:

- `selectbox`
- `multiselect`
- `slider`
- `checkbox`

---

### 10. Hallazgos clave

Se presentan los principales insights obtenidos del análisis exploratorio de datos.

---

## Programación Orientada a Objetos (POO)

El proyecto implementa una clase llamada `DataAnalyzer`, que encapsula diferentes métodos para:

- limpieza de datos
- clasificación de variables
- estadísticas descriptivas
- análisis de churn

Esto permite organizar el código de manera modular y reutilizable.

---

## Conclusiones del análisis

Entre los hallazgos más importantes se identificó que:

- los clientes con contratos **Month-to-month** presentan mayor probabilidad de churn
- los clientes con menor **tenure** tienen mayor tendencia a abandonar la empresa
- los clientes con mayores **MonthlyCharges** presentan mayor fuga
- el método de pago **Electronic check** está asociado a mayor churn
- el servicio de internet **Fiber Optic** muestra mayores tasas de abandono

---

## Enlaces

### 1. Github

Repositorio GitHub:(https://github.com/josedeze/Evaluacion-final)
---
### 2. Streamlit

Aplicación en Streamlit Cloud:(https://evaluacion-final-jose-luis-de-zela-quispe.streamlit.app/)
---
## Autor
Jose Luis De Zela Quispe
---
## Curso
Especialización en Python for Analytics
---
## Año
2026
---
