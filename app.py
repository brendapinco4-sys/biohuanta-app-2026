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

st.divider()

st.header("4. Caracterización de la materia orgánica")

st.write(
    "Determina el contenido de sólidos totales y sólidos volátiles "
    "de los residuos orgánicos que ingresarán al biodigestor."
)

col1, col2 = st.columns(2)

with col1:
    porcentaje_st = st.number_input(
        "Sólidos totales (ST) respecto al residuo húmedo (%)",
        min_value=0.0,
        max_value=100.0,
        value=25.0,
        step=1.0,
        key="porcentaje_st"
    )

with col2:
    porcentaje_sv = st.number_input(
        "Sólidos volátiles (SV) respecto a los ST (%)",
        min_value=0.0,
        max_value=100.0,
        value=80.0,
        step=1.0,
        key="porcentaje_sv"
    )

porcentaje_mezcla = st.number_input(
    "Concentración objetivo de ST en la mezcla (%)",
    min_value=1.0,
    max_value=30.0,
    value=10.0,
    step=0.5,
    key="porcentaje_mezcla"
)

# Cálculos en kg/día
st_kg_dia = residuos_aprovechables * (porcentaje_st / 100)
sv_kg_dia = st_kg_dia * (porcentaje_sv / 100)

# Agua de dilución para alcanzar la concentración objetivo
agua_kg_dia = max(
    0,
    (st_kg_dia / (porcentaje_mezcla / 100))
    - residuos_aprovechables
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Sólidos totales",
    f"{st_kg_dia / 1000:.3f} t/día"
)

col2.metric(
    "Sólidos volátiles",
    f"{sv_kg_dia / 1000:.3f} t/día"
)

col3.metric(
    "Agua de dilución",
    f"{agua_kg_dia / 1000:.3f} t/día"
)

st.divider()

st.header("5. Producción de biogás y metano")

st.write(
    "Estima la producción diaria de biogás y metano a partir "
    "de los sólidos volátiles disponibles."
)

col1, col2 = st.columns(2)

with col1:
    rendimiento_biogas = st.number_input(
        "Rendimiento de biogás (m³/kg SV)",
        min_value=0.0,
        value=0.45,
        step=0.05,
        key="rendimiento_biogas"
    )
    porcentaje_metano = st.number_input(
        "Contenido de metano (%)",
        min_value=0.0,
        max_value=100.0,
        value=60.0,
        step=1.0,
        key="porcentaje_metano"
    )

with col2:
    eficiencia_electrica = st.number_input(
        "Eficiencia eléctrica del generador (%)",
        min_value=0.0,
        max_value=100.0,
        value=35.0,
        step=1.0,
        key="eficiencia_electrica"
    )
    autoconsumo = st.number_input(
        "Autoconsumo eléctrico (%)",
        min_value=0.0,
        max_value=100.0,
        value=10.0,
        step=1.0,
        key="autoconsumo"
    )

pci_metano = 9.97  # Poder calorífico inferior del metano (kWh/m³)

# Producción de gases
biogas_m3_dia = sv_kg_dia * rendimiento_biogas
metano_m3_dia = biogas_m3_dia * (porcentaje_metano / 100)

# Energía química del metano
energia_bruta = metano_m3_dia * pci_metano

# Generación eléctrica
electricidad_bruta = energia_bruta * (eficiencia_electrica / 100)
electricidad_neta = electricidad_bruta * (1 - autoconsumo / 100)

col1, col2, col3 = st.columns(3)
col1.metric("Biogás", f"{biogas_m3_dia:,.2f} m³/día")
col2.metric("Metano", f"{metano_m3_dia:,.2f} m³/día")
col3.metric("Energía química", f"{energia_bruta:,.2f} kWh/día")

col4, col5 = st.columns(2)
col4.metric("Electricidad bruta", f"{electricidad_bruta:,.2f} kWh/día")
col5.metric("Electricidad neta", f"{electricidad_neta:,.2f} kWh/día")

st.divider()

st.header("6. Dimensionamiento del biodigestor")

st.write(
    "Calcula el volumen de trabajo del biodigestor "
    "según el caudal diario de alimentación y el tiempo "
    "de retención hidráulica."
)

col1, col2 = st.columns(2)

with col1:
    tiempo_retencion = st.number_input(
        "Tiempo de retención hidráulica (días)",
        min_value=1,
        value=30,
        step=1,
        key="tiempo_retencion"
    )

with col2:
    margen_seguridad = st.number_input(
        "Margen de seguridad (%)",
        min_value=0,
        max_value=100,
        value=20,
        step=5,
        key="margen_seguridad"
    )

# Caudal de alimentación aproximado:
# residuos húmedos + agua de dilución (densidad ~ 1000 kg/m³)
caudal_alimentacion = (residuos_aprovechables + agua_kg_dia) / 1000
volumen_trabajo = caudal_alimentacion * tiempo_retencion
volumen_diseno = volumen_trabajo * (1 + margen_seguridad / 100)

col1, col2, col3 = st.columns(3)
col1.metric("Alimentación diaria", f"{caudal_alimentacion:,.2f} m³/día")
col2.metric("Volumen de trabajo", f"{volumen_trabajo:,.2f} m³")
col3.metric("Volumen de diseño", f"{volumen_diseno:,.2f} m³")



