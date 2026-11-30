import streamlit as st

st.set_page_config(
    page_title="BioHuanta | Simulador",
    page_icon="🌱",
    layout="wide"
)

st.title("🌱 BIOHUANTA")
st.subheader("Simulador de digestión anaerobia de residuos sólidos municipales")
st.divider()

st.header("1. Caracterización de residuos sólidos")
st.write(
    "Ingresa los datos de la población y las características "
    "de los residuos municipales que serán aprovechados."
)

st.info(
    "Utiliza datos de tu proyecto o fuentes oficiales. "
    "Los valores iniciales están en cero para evitar asumir datos no verificados."
)

# Datos de entrada
col1, col2 = st.columns(2)

with col1:
    st.subheader("Datos de generación")
    poblacion = st.number_input(
        "Población atendida (habitantes)",
        min_value=0,
        value=0,
        step=100
    )

    gpc = st.number_input(
        "Generación per cápita (kg/hab/día)",
        min_value=0.0,
        value=0.0,
        step=0.01
    )

with col2:
    st.subheader("Composición y aprovechamiento")
    fraccion_organica = st.number_input(
        "Residuos orgánicos (%)",
        min_value=0.0,
        max_value=100.0,
        value=0.0,
        step=0.5
    )

    eficiencia = st.number_input(
        "Eficiencia de recolección y segregación (%)",
        min_value=0.0,
        max_value=100.0,
        value=0.0,
        step=1.0
    )

st.divider()

# Cálculos
residuos_totales = poblacion * gpc
residuos_organicos = residuos_totales * (fraccion_organica / 100)
residuos_aprovechables = residuos_organicos * (eficiencia / 100)

st.header("2. Resultados de residuos aprovechables")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Residuos municipales",
    f"{residuos_totales / 1000:.3f} t/día"
)

col2.metric(
    "Residuos orgánicos",
    f"{residuos_organicos / 1000:.3f} t/día"
)

col3.metric(
    "Residuos aprovechables",
    f"{residuos_aprovechables / 1000:.3f} t/día"
)

st.divider()

st.subheader("3. Fórmula utilizada")

st.latex(
    r"R_a = P \times GPC \times F_o \times E"
)

st.write("""
Donde:

- Ra: residuos orgánicos aprovechables (kg/día).
- P: población atendida (habitantes).
- GPC: generación per cápita (kg/hab/día).
- Fo: fracción orgánica expresada como decimal.
- E: eficiencia de recolección y segregación expresada como decimal.
""")

if residuos_aprovechables > 0:
    st.success("Cálculo realizado correctamente.")
else:
    st.warning("Ingresa los datos para obtener los resultados.")

st.caption("BioHuanta | Proyecto académico de Ingeniería Ambiental")
