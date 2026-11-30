import streamlit as st

st.set_page_config(
    page_title="BioHuanta | Simulador",
    page_icon="🌱",
    layout="wide"
)

# Estilos visuales
st.markdown("""
<style>
.stApp {
    background-color: #f4f8f5;
}
.titulo {
    color: #14532d;
    font-size: 42px;
    font-weight: bold;
}
.subtitulo {
    color: #47735a;
    font-size: 19px;
}
.tarjeta {
    background-color: white;
    padding: 22px;
    border-radius: 12px;
    border: 1px solid #dce9df;
}
</style>
""", unsafe_allow_html=True)

# Encabezado
st.markdown('<p class="titulo">🌱 BIOHUANTA</p>',
            unsafe_allow_html=True)

st.markdown(
    '<p class="subtitulo">Sistema de valorización energética '
    'de residuos sólidos municipales mediante digestión anaerobia</p>',
    unsafe_allow_html=True
)

st.divider()

# Presentación
st.header("Bienvenido al simulador")

st.write("""
Esta plataforma permite evaluar el aprovechamiento de los residuos
sólidos orgánicos municipales del distrito de Huanta mediante
la tecnología de digestión anaerobia.

El sistema permitirá estimar la producción de biogás, el potencial
energético, los impactos ambientales y la rentabilidad económica
del proyecto.
""")

# Indicadores principales
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Tecnología", "Digestión anaerobia")

with col2:
    st.metric("Producto principal", "Biogás")

with col3:
    st.metric("Aplicación", "Huanta")

st.divider()

st.subheader("Módulos del simulador")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### ⚙️ Evaluación técnica")
    st.write("Cálculo de residuos aprovechables, sólidos, biogás y energía.")

with col2:
    st.markdown("### 💰 Evaluación económica")
    st.write("Inversión, costos operativos, VAN, TIR y periodo de recuperación.")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🌎 Evaluación ambiental")
    st.write("Estimación de emisiones evitadas y aprovechamiento del digestato.")

with col2:
    st.markdown("### 🏭 Tecnologías")
    st.write("Tipos de biodigestores y aplicaciones del biogás.")

st.divider()

st.caption("Proyecto académico de Ingeniería Ambiental | Huanta, Perú")
   
