import streamlit as st

# Configuración de la aplicación
st.set_page_config(
    page_title="BioHuanta",
    page_icon="🌱",
    layout="wide"
)

# Título principal
st.title("🌱 BioHuanta")

# Descripción
st.subheader(
    "Aplicativo de valorización energética de residuos sólidos municipales"
)

st.write(
    """
    Bienvenido al simulador de digestión anaerobia de residuos sólidos
    orgánicos del distrito de Huanta.

    Esta herramienta permitirá estimar la producción de biogás,
    generación de energía, impactos ambientales y rentabilidad económica.
    """
)

st.info("Proyecto académico de Ingeniería Ambiental")
