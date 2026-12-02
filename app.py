"""Tarea 4, UNAD. Continuación del EDA de IBM HR de la Tarea 3.
Código preparado con apoyo de ChatGPT; trazabilidad en el notebook.
"""
from pathlib import Path
import hashlib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import streamlit as st

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="Personas | Retiro e ingresos", page_icon="📊", layout="wide")
sns.set_theme(style="whitegrid", palette=["#147d92", "#e29b58"])
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False})
st.markdown("""<style>
.block-container {padding-top:2rem; max-width:1450px}
[data-testid="stMetric"] {background:#edf5f6;border-radius:12px;padding:16px;border-left:4px solid #147d92}
[data-testid="stSidebar"] {background:#edf3f5}
h1,h2,h3 {color:#163848}
</style>""", unsafe_allow_html=True)

@st.cache_data
def cargar_datos():
    datos = pd.read_csv(ROOT / "IBM_HR_Attrition.csv")
    columnas = {"Attrition", "Department", "OverTime", "MonthlyIncome", "TotalWorkingYears", "YearsAtCompany"}
    if not columnas.issubset(datos.columns):
        raise ValueError("El CSV no contiene las columnas del análisis de la Tarea 3.")
    return datos


def prueba_welch(datos):
    """Mismo contraste bilateral de la Parte 1 de Tarea 3; Yes menos No."""
    a = datos.loc[datos.Attrition.eq("Yes"), "MonthlyIncome"].dropna()
    b = datos.loc[datos.Attrition.eq("No"), "MonthlyIncome"].dropna()
    if min(len(a), len(b)) < 2 or a.var() + b.var() == 0:
        return None
    resultado = stats.ttest_ind(a, b, equal_var=False, alternative="two-sided")
    if not np.isfinite(resultado.pvalue):
        return None
    return a, b, resultado


def mostrar_figura(fig):
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


def formato(x, decimales=2):
    return f"{x:,.{decimales}f}".replace(",", "X").replace(".", ",").replace("X", ".")

try:
    original = cargar_datos()
except (OSError, ValueError) as error:
    st.error(f"No se pudo cargar el archivo: {error}")
    st.stop()

with st.sidebar:
    st.markdown("## Explora los datos")
    st.caption("Cada filtro actualiza las métricas, la tabla y las figuras.")
    departamentos = st.multiselect("Departamento", sorted(original.Department.unique()), default=sorted(original.Department.unique()))
    horas = st.selectbox("Horas extra", ["Todas", "Sí", "No"])
    ingreso = st.slider("Rango de ingreso mensual", int(original.MonthlyIncome.min()), int(original.MonthlyIncome.max()), (int(original.MonthlyIncome.min()), int(original.MonthlyIncome.max())))
    st.caption("Ingresos en unidades originales del archivo; no son pesos colombianos.")
    st.divider()
    st.markdown("**Yiseth Gualteros Jaime**  \nGrupo 2 · UNAD  \nProgramación para el análisis de datos")
    st.caption("Dataset ficticio IBM HR · Tarea 4 · 2026")

filtro = original.Department.isin(departamentos) & original.MonthlyIncome.between(*ingreso)
if horas != "Todas":
    filtro &= original.OverTime.eq("Yes" if horas == "Sí" else "No")
df = original.loc[filtro].copy()

st.caption("PROGRAMACIÓN PARA EL ANÁLISIS DE DATOS · UNAD · TAREA 4")
st.title("Personas, ingresos y retiro laboral")
st.markdown("**IBM HR Analytics Employee Attrition & Performance** · Del análisis exploratorio a una conversación con los datos.")
st.info("Datos ficticios con fines académicos. Las asociaciones ayudan a formular preguntas; no demuestran las causas del retiro ni describen a una empresa real.")
st.header("Exploración de datos")
st.caption(f"Selección actual: {len(df):,} de {len(original):,} registros. La proporción de retiro describe este archivo y no una tasa anual.")
cols = st.columns(4)
cols[0].metric("Registros", formato(len(df), 0))
cols[1].metric("Ingreso medio", formato(df.MonthlyIncome.mean()) if len(df) else "Sin datos")
cols[2].metric("Desviación del ingreso", formato(df.MonthlyIncome.std()) if len(df)>1 else "No calculable", help="Mide cuánto varían los ingresos alrededor del promedio. Se calcula con la convención muestral (ddof=1).")
cols[3].metric("Registros con retiro", formato(df.Attrition.eq("Yes").mean()*100) + " %" if len(df) else "Sin datos")

if df.empty:
    st.warning("No hay registros con esta combinación. Selecciona un departamento o amplía el rango de ingreso.")
    st.stop()

with st.expander("Consultar y descargar los registros seleccionados"):
    st.dataframe(df, hide_index=True, width="stretch")
    st.download_button("Descargar selección CSV", df.to_csv(index=False).encode("utf-8"), "seleccion_IBM_HR.csv", "text/csv")

st.header("Visualizaciones")
st.caption("Se retoman los gráficos 1, 2, 4 y 7 de la Parte 3 de Tarea 3. Todos usan la selección activa.")
col1, col2 = st.columns(2)
with col1:
    st.subheader("¿Cuántos permanecen y cuántos se retiraron?")
    fig, ax = plt.subplots(figsize=(7, 4))
    conteos = df.Attrition.value_counts().reindex(["No", "Yes"], fill_value=0)
    barras = ax.bar(["Permanece", "Se retiró"], conteos, color=["#147d92", "#e29b58"])
    ax.bar_label(barras, padding=4)
    ax.set(ylabel="Número de registros", ylim=(0, max(conteos.max()*1.18, 1)))
    mostrar_figura(fig)
with col2:
    st.subheader("¿Cómo se distribuyen los ingresos?")
    fig, ax = plt.subplots(figsize=(7, 4))
    graf = df.assign(Situación=df.Attrition.map({"No":"Permanece", "Yes":"Se retiró"}))
    sns.boxplot(data=graf, x="Situación", y="MonthlyIncome", order=["Permanece", "Se retiró"], color="#a2cfd5", ax=ax)
    ax.set(xlabel="Situación registrada", ylabel="Ingreso mensual · unidades originales")
    mostrar_figura(fig)
    st.caption("La línea central es el ingreso intermedio; la caja contiene la mitad central de los valores. Los puntos separados no son necesariamente errores.")

col3, col4 = st.columns(2)
with col3:
    st.subheader("Experiencia laboral e ingreso")
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.scatterplot(data=graf, x="TotalWorkingYears", y="MonthlyIncome", hue="Situación", hue_order=["Permanece", "Se retiró"], alpha=.45, s=24, ax=ax)
    ax.set(xlabel="Experiencia laboral total · años", ylabel="Ingreso mensual · unidades originales")
    mostrar_figura(fig)
with col4:
    st.subheader("Retiro por departamento y horas extra")
    tabla = df.assign(Retiro=df.Attrition.eq("Yes").astype(int)).groupby(["Department","OverTime"], observed=True).Retiro.agg(["mean","size"]).reset_index()
    tabla["Porcentaje"] = tabla["mean"]*100
    tabla["Departamento"] = tabla.Department.map({"Research & Development":"Investigación y desarrollo", "Sales":"Ventas", "Human Resources":"Recursos humanos"})
    tabla["Horas extra"] = tabla.OverTime.map({"Yes":"Sí", "No":"No"})
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.barplot(data=tabla, y="Departamento", x="Porcentaje", hue="Horas extra", hue_order=["No", "Sí"], errorbar=None, ax=ax)
    ax.set(xlabel="Registros con retiro dentro de cada grupo · %", ylabel="", xlim=(0,100))
    mostrar_figura(fig)
    st.caption("Cada porcentaje usa como base su propio departamento y condición de horas extra. Una categoría ausente no equivale a 0 %.")
    with st.expander("Ver tamaños de los grupos"):
        st.dataframe(tabla[["Departamento","Horas extra","size","Porcentaje"]].rename(columns={"size":"Registros"}).round(2), hide_index=True)

st.header("Validación estadística")
st.markdown("**Resultado original de Tarea 3 · archivo completo**")
a, b, resultado = prueba_welch(original)
st.write(f"El ingreso medio fue {formato(a.mean())} en los registros con retiro y {formato(b.mean())} en los registros sin retiro. La diferencia observada es {formato(a.mean()-b.mean())} unidades (con retiro menos sin retiro).")
st.write("La comparación respalda una diferencia de ingresos medios dentro del ejercicio. No demuestra que un ingreso menor provoque el retiro: los cargos, la experiencia y otras condiciones también pueden influir en la comparación.")
with st.expander("Detalle técnico del contraste original"):
    st.write(f"Prueba t de Welch bilateral: t = {resultado.statistic:.6f}; p = {resultado.pvalue:.6e}; α = 0,05. n con retiro = {len(a)}; n sin retiro = {len(b)}.")
    st.write("H₀: igualdad de medias; H₁: medias diferentes. Se rechaza H₀ bajo los supuestos del ejercicio. Welch permite varianzas diferentes; se asumen observaciones independientes y medias con aproximación adecuada. Los datos ficticios no permiten inferencias sobre trabajadores reales.")
with st.expander("Explorar la misma comparación con los filtros activos"):
    comparacion = prueba_welch(df)
    if comparacion is None:
        st.warning("Se necesitan al menos dos registros por situación y variación suficiente para realizar la comparación.")
    else:
        af, bf, rf = comparacion
        st.write(f"Selección actual: n con retiro = {len(af)}, n sin retiro = {len(bf)}; t = {rf.statistic:.4f}; p = {rf.pvalue:.4e}.")
        st.write("Esta comparación es exploratoria y cambia al filtrar. No sustituye el resultado original ni confirma efectos causales. Probar muchos filtros aumenta la posibilidad de encontrar diferencias por azar.")

st.header("Hallazgos para tomar decisiones")
st.caption("La siguiente narrativa y sus dos figuras resumen el archivo completo, para conservar los hallazgos de Tarea 3. Las figuras anteriores sí cambian con los filtros.")
st.markdown((ROOT / "narrativa.md").read_text(encoding="utf-8"))
col5, col6 = st.columns(2)
with col5:
    tasas = original.assign(Retiro=original.Attrition.eq("Yes")).groupby("OverTime").Retiro.mean().reindex(["No","Yes"])*100
    fig, ax = plt.subplots(figsize=(7, 3.6))
    bars = ax.bar(["Sin horas extra", "Con horas extra"], tasas, color=["#147d92", "#e29b58"])
    ax.bar_label(bars, labels=[f"{x:.2f} %" for x in tasas], padding=4)
    ax.set(title="Mayor proporción de retiro en registros con horas extra", ylabel="Registros con retiro · %", ylim=(0,40))
    mostrar_figura(fig)
with col6:
    medias = original.groupby("Attrition").MonthlyIncome.mean().reindex(["No","Yes"])
    fig, ax = plt.subplots(figsize=(7, 3.6))
    bars = ax.bar(["Permanece", "Se retiró"], medias, color=["#147d92", "#e29b58"])
    ax.bar_label(bars, labels=[f"{x:,.2f}" for x in medias], padding=4)
    ax.set(title="Menor ingreso medio en registros con retiro", ylabel="Ingreso mensual · unidades originales", ylim=(0,8200))
    mostrar_figura(fig)

with st.expander("Acerca del análisis y su trazabilidad"):
    st.code("SHA-256 del CSV: " + hashlib.sha256((ROOT / "IBM_HR_Attrition.csv").read_bytes()).hexdigest(), language="text")
    st.markdown("Dataset D de Tarea 3: IBM HR Analytics Employee Attrition & Performance. Se conserva el CSV original completo, sin eliminar ingresos atípicos. No contiene fechas para analizar una evolución temporal. La desviación estándar usa ddof=1. Código y borradores preparados con apoyo de ChatGPT; la estudiante debe revisar y argumentar las interpretaciones antes de entregar.")
    st.markdown("Fuente: [Kaggle · IBM HR](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset). Referencias metodológicas: [Streamlit](https://docs.streamlit.io) y [SciPy · Welch](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html).")
