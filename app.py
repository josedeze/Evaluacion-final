import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from io import StringIO
import io

st.set_page_config(page_title="Telco Customer Churn EDA", layout="wide")

# =========================
# CLASE POO
# =========================
class DataAnalyzer:
    def __init__(self, df):
        self.df = df.copy()

    def clean_data(self):
        if "TotalCharges" in self.df.columns:
            self.df["TotalCharges"] = pd.to_numeric(self.df["TotalCharges"], errors="coerce")
        return self.df

    def get_nulls(self):
        return self.df.isnull().sum().sort_values(ascending=False)

    def classify_variables(self):
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns.tolist()
        categorical_cols = self.df.select_dtypes(exclude=[np.number]).columns.tolist()
        return numeric_cols, categorical_cols

    def describe_data(self):
        return self.df.describe(include="all")

    def mode_summary(self):
        modes = {}
        for col in self.df.columns:
            mode_val = self.df[col].mode(dropna=True)
            modes[col] = mode_val.iloc[0] if not mode_val.empty else np.nan
        return pd.DataFrame(modes.items(), columns=["Variable", "Moda"])

    def churn_rate(self):
        if "Churn" in self.df.columns:
            return self.df["Churn"].value_counts(normalize=True) * 100
        return None


# =========================
# FUNCIONES
# =========================
def show_home():
    st.title("Proyecto EDA - Telco Customer Churn")
    st.write("**Autor:** Jose Luis De Zela Quispe")
    st.write("**Curso:** Especialización en Python for Analytics")
    st.write("**Año:** 2026")

    st.markdown("""
    ### Objetivo del proyecto
    Analizar exploratoriamente el dataset **TelcoCustomerChurn** para identificar
    patrones asociados a la fuga de clientes, aplicando limpieza, transformación,
    estadística descriptiva y visualización de datos.

    ### Dataset
    El archivo contiene información sobre:
    - permanencia del cliente (`tenure`)
    - servicios contratados
    - cargos mensuales y totales
    - tipo de contrato
    - método de pago
    - churn (`Yes` / `No`)

    ### Tecnologías utilizadas
    - Python
    - Pandas
    - NumPy
    - Matplotlib
    - Seaborn
    - Streamlit
    """)


def load_data(uploaded_file):
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            return df
        except Exception as e:
            st.error(f"Error al cargar el archivo: {e}")
            return None
    return None


def show_dataset_module(df):
    st.subheader("Carga del Dataset")
    st.success("Archivo cargado correctamente")

    col1, col2 = st.columns(2)
    with col1:
        st.write("**Vista previa del dataset**")
        st.dataframe(df.head(), use_container_width=True)

    with col2:
        st.write("**Dimensiones del dataset**")
        st.write(f"Filas: **{df.shape[0]}**")
        st.write(f"Columnas: **{df.shape[1]}**")


def show_eda(df):
    analyzer = DataAnalyzer(df)
    df = analyzer.clean_data()

    tabs = st.tabs([
        "1. Info general",
        "2. Clasificación variables",
        "3. Estadísticas descriptivas",
        "4. Valores faltantes",
        "5. Distribución numéricas",
        "6. Categóricas",
        "7. Numérico vs Churn",
        "8. Categórico vs Churn",
        "9. Análisis dinámico",
        "10. Hallazgos clave"
    ])

    # 1
    with tabs[0]:
        st.subheader("Información general del dataset")

        buffer = io.StringIO()
        df.info(buf=buffer)
        info_str = buffer.getvalue()

        col1, col2 = st.columns(2)
        with col1:
            st.text("df.info()")
            st.code(info_str)

        with col2:
            st.write("**Tipos de datos**")
            dtypes_df = pd.DataFrame(df.dtypes, columns=["Tipo de dato"])
            st.dataframe(dtypes_df, use_container_width=True)

        st.write("**Conteo de valores nulos**")
        st.dataframe(analyzer.get_nulls().reset_index().rename(columns={"index": "Variable", 0: "Nulos"}), use_container_width=True)

    # 2
    with tabs[1]:
        st.subheader("Clasificación de variables")

        numeric_cols, categorical_cols = analyzer.classify_variables()

        col1, col2 = st.columns(2)
        with col1:
            st.write(f"**Variables numéricas ({len(numeric_cols)})**")
            st.write(numeric_cols)

        with col2:
            st.write(f"**Variables categóricas ({len(categorical_cols)})**")
            st.write(categorical_cols)

    # 3
    with tabs[2]:
        st.subheader("Estadísticas descriptivas")

        st.write("**Resumen estadístico general**")
        st.dataframe(df.describe(include="all").T, use_container_width=True)

        numeric_cols, _ = analyzer.classify_variables()
        if numeric_cols:
            selected_stat_col = st.selectbox("Selecciona una variable numérica", numeric_cols, key="stat_col")
            media = df[selected_stat_col].mean()
            mediana = df[selected_stat_col].median()
            moda = df[selected_stat_col].mode().iloc[0] if not df[selected_stat_col].mode().empty else np.nan
            std = df[selected_stat_col].std()

            st.write(f"**Media:** {media:.2f}")
            st.write(f"**Mediana:** {mediana:.2f}")
            st.write(f"**Moda:** {moda}")
            st.write(f"**Desviación estándar:** {std:.2f}")

    # 4
    with tabs[3]:
        st.subheader("Análisis de valores faltantes")

        nulls = df.isnull().sum()
        nulls_df = nulls[nulls > 0].sort_values(ascending=False)

        if nulls_df.empty:
            st.success("No se encontraron valores faltantes.")
        else:
            st.write("**Conteo de nulos por variable**")
            st.dataframe(nulls_df.reset_index().rename(columns={"index": "Variable", 0: "Nulos"}), use_container_width=True)

            fig, ax = plt.subplots(figsize=(8, 4))
            nulls_df.plot(kind="bar", ax=ax)
            ax.set_title("Valores faltantes por variable")
            ax.set_ylabel("Cantidad")
            st.pyplot(fig)

            st.info("Se observa que la variable TotalCharges presenta valores faltantes luego de convertirla a formato numérico.")

    # 5
    with tabs[4]:
        st.subheader("Distribución de variables numéricas")

        numeric_cols, _ = analyzer.classify_variables()
        selected_nums = st.multiselect(
            "Selecciona variables numéricas",
            numeric_cols,
            default=numeric_cols[:3] if len(numeric_cols) >= 3 else numeric_cols
        )

        if selected_nums:
            for col in selected_nums:
                fig, ax = plt.subplots(figsize=(8, 4))
                sns.histplot(df[col].dropna(), kde=True, ax=ax)
                ax.set_title(f"Distribución de {col}")
                st.pyplot(fig)

    # 6
    with tabs[5]:
        st.subheader("Análisis de variables categóricas")

        _, categorical_cols = analyzer.classify_variables()
        selected_cat = st.selectbox("Selecciona una variable categórica", categorical_cols, key="cat_col")

        counts = df[selected_cat].value_counts()
        proportions = df[selected_cat].value_counts(normalize=True) * 100

        col1, col2 = st.columns(2)
        with col1:
            st.write("**Conteos**")
            st.dataframe(counts.reset_index().rename(columns={"index": selected_cat, selected_cat: "Conteo"}), use_container_width=True)

        with col2:
            st.write("**Proporciones (%)**")
            st.dataframe(proportions.reset_index().rename(columns={"index": selected_cat, selected_cat: "Porcentaje"}), use_container_width=True)

        fig, ax = plt.subplots(figsize=(8, 4))
        sns.countplot(data=df, x=selected_cat, order=counts.index, ax=ax)
        ax.set_title(f"Conteo de {selected_cat}")
        ax.tick_params(axis='x', rotation=45)
        st.pyplot(fig)

    # 7
    with tabs[6]:
        st.subheader("Análisis bivariado: numérico vs categórico (Churn)")

        numeric_cols, _ = analyzer.classify_variables()
        num_col = st.selectbox("Selecciona una variable numérica", numeric_cols, key="num_vs_churn")

        fig, ax = plt.subplots(figsize=(8, 4))
        sns.boxplot(data=df, x="Churn", y=num_col, ax=ax)
        ax.set_title(f"{num_col} vs Churn")
        st.pyplot(fig)

        grouped = df.groupby("Churn")[num_col].agg(["mean", "median", "std"]).reset_index()
        st.dataframe(grouped, use_container_width=True)

    # 8
    with tabs[7]:
        st.subheader("Análisis bivariado: categórico vs categórico (Churn)")

        _, categorical_cols = analyzer.classify_variables()
        cat_options = [col for col in categorical_cols if col != "Churn"]
        cat_col = st.selectbox("Selecciona una variable categórica", cat_options, key="cat_vs_churn")

        crosstab = pd.crosstab(df[cat_col], df["Churn"], normalize="index") * 100
        st.dataframe(crosstab, use_container_width=True)

        fig, ax = plt.subplots(figsize=(8, 4))
        sns.countplot(data=df, x=cat_col, hue="Churn", ax=ax)
        ax.set_title(f"{cat_col} vs Churn")
        ax.tick_params(axis='x', rotation=45)
        st.pyplot(fig)

    # 9
    with tabs[8]:
        st.subheader("Análisis dinámico con parámetros seleccionados")

        numeric_cols, categorical_cols = analyzer.classify_variables()
        cat_options = [col for col in categorical_cols if col != "customerID"]

        selected_cat = st.selectbox("Selecciona columna categórica", cat_options, key="dynamic_cat")
        selected_num = st.selectbox("Selecciona columna numérica", numeric_cols, key="dynamic_num")
        top_n = st.slider("Número máximo de categorías a mostrar", 2, 10, 5)
        show_table = st.checkbox("Mostrar tabla resumen", value=True)

        top_categories = df[selected_cat].value_counts().head(top_n).index
        filtered_df = df[df[selected_cat].isin(top_categories)]

        summary = filtered_df.groupby(selected_cat)[selected_num].agg(["mean", "median", "count"]).sort_values("mean", ascending=False)

        fig, ax = plt.subplots(figsize=(8, 4))
        sns.barplot(x=summary.index, y=summary["mean"], ax=ax)
        ax.set_title(f"Promedio de {selected_num} por {selected_cat}")
        ax.tick_params(axis='x', rotation=45)
        st.pyplot(fig)

        if show_table:
            st.dataframe(summary, use_container_width=True)

    # 10
    with tabs[9]:
        st.subheader("Hallazgos clave")

        churn_rate = analyzer.churn_rate()
        if churn_rate is not None:
            st.write("**Tasa de churn (%)**")
            st.dataframe(churn_rate.reset_index().rename(columns={"index": "Churn", "Churn": "Porcentaje"}), use_container_width=True)

        st.markdown("""
        ### Insights principales
        1. Los clientes con contrato **Month-to-month** presentan una mayor proporción de churn.
        2. Los clientes con **Fiber optic** muestran una fuga más alta que otros tipos de servicio.
        3. Los clientes que pagan con **Electronic check** presentan mayor churn.
        4. Los clientes que abandonan la empresa suelen tener **menor tenure**.
        5. Los clientes con churn tienden a tener **MonthlyCharges más altos**.
        """)


def show_conclusions():
    st.subheader("Conclusiones finales")
    st.markdown("""
    1. La fuga de clientes se concentra más en usuarios con contratos mensuales, lo que sugiere menor compromiso comercial.

    2. Los clientes con menor antigüedad (`tenure`) presentan una mayor tendencia a abandonar la empresa, por lo que los primeros meses son críticos para la retención.

    3. Un mayor cargo mensual (`MonthlyCharges`) parece estar asociado a mayor churn, lo que indica sensibilidad al precio o percepción de bajo valor.

    4. El servicio de internet por fibra óptica muestra una mayor proporción de churn respecto a DSL o clientes sin internet, lo que merece una revisión de experiencia o precios.

    5. El método de pago `Electronic check` presenta una alta tasa de churn, lo que puede señalar perfiles menos fidelizados o segmentos de mayor riesgo.
    """)


# =========================
# APP PRINCIPAL
# =========================
st.sidebar.title("Menú principal")
menu = st.sidebar.radio(
    "Ir a:",
    ["Home", "Carga del Dataset", "EDA", "Conclusiones"]
)

uploaded_file = st.sidebar.file_uploader("Sube tu archivo CSV", type=["csv"])

if menu == "Home":
    show_home()

elif menu == "Carga del Dataset":
    if uploaded_file is None:
        st.warning("Por favor, carga primero el archivo CSV desde el sidebar.")
    else:
        df = load_data(uploaded_file)
        if df is not None:
            show_dataset_module(df)

elif menu == "EDA":
    if uploaded_file is None:
        st.warning("Debes cargar el dataset antes de ejecutar el análisis.")
    else:
        df = load_data(uploaded_file)
        if df is not None:
            show_eda(df)

elif menu == "Conclusiones":
    show_conclusions()