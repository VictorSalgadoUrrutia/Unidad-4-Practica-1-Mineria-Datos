import pandas as pd
import streamlit as st

# ====== CONFIGURACIÓN DE LA APP ======
st.set_page_config(page_title="OLAP con Streamlit", layout="wide")
st.title("📊 Análisis OLAP Interactivo con Streamlit")

# ====== CARGA DE DATOS ======
@st.cache_data
def cargar_datos():
    df = pd.read_csv('ventas.csv', parse_dates=['Fecha'])
    df['Mes'] = df['Fecha'].dt.month
    df['Año'] = df['Fecha'].dt.year
    df['Trimestre'] = df['Fecha'].dt.to_period('Q')
    return df

df = cargar_datos()

st.sidebar.header("🎯 Filtros")
producto = st.sidebar.selectbox("Selecciona un producto", sorted(df['Producto'].unique()))
region = st.sidebar.selectbox("Selecciona una región", sorted(df['Región'].unique()))

# ====== SLICE & DICE ======
st.subheader("🔍 Slice & Dice: Ventas filtradas por producto y región")
filtro = df[(df['Producto'] == producto) & (df['Región'] == region)]
st.dataframe(filtro, use_container_width=True)

# ====== ROLL-UP ======
st.subheader("📈 Roll-up: Ventas por Año y Producto")
rollup = df.groupby(['Año', 'Producto'])['Ventas'].sum().reset_index()
st.dataframe(rollup, use_container_width=True)
st.bar_chart(rollup.pivot(index='Año', columns='Producto', values='Ventas').fillna(0))

# ====== DRILL-DOWN ======
st.subheader("🔎 Drill-down: Ventas por Año, Mes y Producto")
drill = df.groupby(['Año', 'Mes', 'Producto'])['Ventas'].sum().reset_index()
st.dataframe(drill, use_container_width=True)

# ====== PIVOT: Gráfico comparativo por región y producto ======
st.subheader("🏷 Ventas por Región y Producto")
pivot = df.pivot_table(values='Ventas', index='Región', columns='Producto', aggfunc='sum', fill_value=0)
st.dataframe(pivot, use_container_width=True)
st.bar_chart(pivot)

# ====== TOTALIZADOR ======
st.subheader("📌 Resumen General de Ventas")
col1, col2, col3 = st.columns(3)
col1.metric("Total de Ventas", f"${df['Ventas'].sum():,.0f}")

col2.metric("Años Analizados", df['Año'].nunique())
col3.metric("Productos", df['Producto'].nunique())

# ====== NOTA FINAL ======
st.markdown("---")
st.info("💡 Consejo: Puedes combinar filtros para aplicar múltiples dimensiones OLAP.")