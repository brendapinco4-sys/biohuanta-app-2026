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

st.divider()

st.header("7. Tecnologías de digestión anaerobia")

st.write(
    "En esta sección se presentan las principales tecnologías "
    "utilizadas para transformar residuos orgánicos en biogás."
)

col1, col2 = st.columns(2)

with col1:
    tipo_digestion = st.selectbox(
        "Selecciona el tipo de digestión",
        ["Digestión húmeda", "Digestión seca"]
    )

    if tipo_digestion == "Digestión húmeda":
        st.info(
            "**Digestión húmeda (8–12 % ST):** Mezcla bombeable con agua, "
            "requiere sistemas de agitación continua y facilita el transporte "
            "de la alimentación en el reactor."
        )
    else:
        st.info(
            "**Digestión seca (20–40 % ST):** Trabaja con residuos de alto "
            "contenido de sólidos, requiere menor volumen de reactor y "
            "consume poca agua de dilución."
        )

    tipo_reactor = st.selectbox(
        "Selecciona el tipo de biodigestor",
        [
            "Reactor de mezcla completa (CSTR)",
            "Biodigestor tipo laguna cubierta",
            "Biodigestor de flujo pistón (PFR)",
            "Biodigestor tubular / geomembrana"
        ]
    )

    if tipo_reactor == "Reactor de mezcla completa (CSTR)":
        st.write("**CSTR:** Ideal para residuos orgánicos municipales triturados y diluidos; permite un control preciso de temperatura y agitación.")
    elif tipo_reactor == "Biodigestor tipo laguna cubierta":
        st.write("**Laguna cubierta:** Bajo costo de inversión y operación sencilla, recomendado cuando se dispone de amplias áreas de terreno.")
    elif tipo_reactor == "Biodigestor de flujo pistón (PFR)":
        st.write("**Flujo pistón:** Adecuado para mezclas más espesas (digestión semiseca) sin necesidad de agitación mecánica intensa.")
    else:
        st.write("**Tubular / geomembrana:** Tecnología económica y modular, útil para proyectos piloto o escalas descentralizadas.")

with col2:
    regimen_temp = st.selectbox(
        "Régimen de temperatura",
        ["Mesofílico (35–40 °C)", "Termofílico (50–55 °C)"]
    )

    if regimen_temp == "Mesofílico (35–40 °C)":
        st.info(
            "**Régimen mesofílico:** Proceso más estable, menor consumo "
            "energético para calentamiento y alta tolerancia a variaciones "
            "en la composición de los residuos."
        )
    else:
        st.info(
            "**Régimen termofílico:** Mayor velocidad de degradación y "
            "producción de biogás, además de mejor higienización del digestato, "
            "aunque requiere mayor control y energía térmica."
        )

    uso_biogas = st.selectbox(
        "Aprovechamiento del biogás",
        [
            "Generación eléctrica",
            "Cogeneración (electricidad y calor)",
            "Energía térmica directa",
            "Purificación a biometano"
        ]
    )

    if uso_biogas == "Generación eléctrica":
        st.write("**Electricidad:** Uso de motogeneradores a biogás para abastecer la planta o inyectar energía a la red.")
    elif uso_biogas == "Cogeneración (electricidad y calor)":
        st.write("**Cogeneración (CHP):** Aprovecha tanto la electricidad como el calor de escape para calefaccionar el biodigestor.")
    elif uso_biogas == "Energía térmica directa":
        st.write("**Calor directo:** Combustión en calderas o quemadores para procesos industriales o secado del digestato.")
    else:
        st.write("**Biometano:** Remoción de CO₂ y H₂S para obtener gas equivalente al gas natural vehicular o domiciliario.")



st.divider()

st.header("8. Marco normativo ambiental peruano")

st.write(
    "Esta sección presenta las principales disposiciones "
    "legales relacionadas con la gestión de residuos sólidos, "
    "la valorización energética y la evaluación ambiental."
)

norma = st.selectbox(
    "Selecciona una norma para conocer su aplicación",
    [
        "Decreto Legislativo 1278",
        "Ley 32212",
        "Decreto Supremo 014-2017-MINAM",
        "Decreto Supremo 001-2022-MINAM",
        "Ley 27446 y Decreto Supremo 019-2009-MINAM",
        "Decreto Legislativo 1002"
    ],
    key="norma_ambiental"
)

normas_info = {
    "Decreto Legislativo 1278": """
    **Ley de Gestión Integral de Residuos Sólidos.**
    Establece principios, obligaciones y responsabilidades para la gestión integral de los residuos sólidos en el Perú.
    
    **Aplicación en BioHuanta:** Sustenta la economía circular, el aprovechamiento y la valorización energética de los residuos orgánicos municipales.
    """,
    "Ley 32212": """
    **Ley que modifica la Ley de Gestión Integral de Residuos Sólidos (publicada en diciembre de 2024).**
    Actualiza disposiciones sobre el manejo, la infraestructura y la gobernanza de los residuos sólidos municipales y no municipales.
    
    **Aplicación en BioHuanta:** Brinda el marco legal vigente para el diseño y operación de plantas de valorización en municipalidades como Huanta.
    """,
    "Decreto Supremo 014-2017-MINAM": """
    **Reglamento del Decreto Legislativo 1278.**
    Regula los procesos operativos de segregación en la fuente, recolección selectiva, acondicionamiento y valorización de residuos.
    
    **Aplicación en BioHuanta:** Define los requisitos técnicos para las plantas de valorización de residuos sólidos orgánicos.
    """,
    "Decreto Supremo 001-2022-MINAM": """
    **Decreto Supremo que modifica el Reglamento del D. Leg. 1278.**
    Precisa criterios técnicos para la infraestructura de valorización, compostaje, digestión anaerobia y comercialización de subproductos.
    
    **Aplicación en BioHuanta:** Respalda el aprovechamiento del biogás y el uso del digestato estabilizado como mejorador de suelos.
    """,
    "Ley 27446 y Decreto Supremo 019-2009-MINAM": """
    **Ley del Sistema Nacional de Evaluación de Impacto Ambiental (SEIA) y su Reglamento.**
    Establece la obligatoriedad de identificar, prevenir y mitigar los impactos ambientales de proyectos de inversión pública o privada.
    
    **Aplicación en BioHuanta:** Determina la certificación ambiental aplicable antes de construir e implementar una planta de digestión anaerobia.
    """,
    "Decreto Legislativo 1002": """
    **Decreto Legislativo de Promoción de la Inversión para la Generación de Electricidad con el Uso de Energías Renovables.**
    Declara de interés nacional el aprovechamiento de Recursos Energéticos Renovables (RER), incluyendo la biomasa y el biogás.
    
    **Aplicación en BioHuanta:** Promueve la generación eléctrica a partir del biogás obtenido de los residuos sólidos orgánicos.
    """
}

st.info(normas_info[norma])

st.divider()

st.header("9. Evaluación de impactos ambientales")

st.write(
    "Identificación de los principales impactos ambientales "
    "asociados a la construcción y operación de una planta "
    "de digestión anaerobia."
)

st.subheader("Impactos ambientales")

impactos = {
    "Impactos positivos": [
        "Reducción de residuos orgánicos enviados a disposición final.",
        "Aprovechamiento energético del biogás.",
        "Posible reducción de emisiones de metano.",
        "Obtención de digestato aprovechable, previo tratamiento y control."
    ],
    "Impactos negativos potenciales": [
        "Generación de olores por manejo inadecuado de residuos.",
        "Riesgo de fugas de biogás y metano.",
        "Generación de lixiviados y aguas residuales.",
        "Ruido por operación de equipos y generadores.",
        "Riesgos de incendio o explosión por manejo del biogás."
    ]
}

tipo_impacto = st.selectbox(
    "Selecciona el tipo de impacto",
    ["Impactos positivos", "Impactos negativos potenciales"],
    key="tipo_impacto"
)

for impacto in impactos[tipo_impacto]:
    st.write(f"- {impacto}")

st.subheader("Estimación de emisiones evitadas (CO₂ equivalente)")

col1, col2 = st.columns(2)

with col1:
    eficiencia_captura = st.number_input(
        "Eficiencia de captura de metano (%)",
        min_value=0.0,
        max_value=100.0,
        value=90.0,
        step=1.0,
        key="eficiencia_captura"
    )
    pcg_metano = st.number_input(
        "Potencial de calentamiento global del metano (GWP)",
        min_value=1.0,
        value=28.0,
        step=1.0,
        key="pcg_metano"
    )

with col2:
    eficiencia_destruccion = st.number_input(
        "Eficiencia de destrucción térmica del metano (%)",
        min_value=0.0,
        max_value=100.0,
        value=98.0,
        step=1.0,
        key="eficiencia_destruccion"
    )
    factor_emision_red = st.number_input(
        "Factor de emisión eléctrico nacional (kg CO₂e/kWh)",
        min_value=0.0,
        value=0.45,
        step=0.01,
        key="factor_emision_red"
    )

densidad_metano = 0.69  # kg/m³ en condiciones estándar de operación

metano_destruido = metano_m3_dia * (eficiencia_captura / 100) * (eficiencia_destruccion / 100)
co2e_metano_dia = (metano_destruido * densidad_metano * pcg_metano) / 1000
co2e_electricidad_dia = (electricidad_neta * factor_emision_red) / 1000
co2e_total_anual = (co2e_metano_dia + co2e_electricidad_dia) * 365

col1, col2, col3, col4 = st.columns(4)
col1.metric("Metano destruido", f"{metano_destruido:,.2f} m³/día")
col2.metric("CO₂e evitado por metano", f"{co2e_metano_dia:,.2f} t/día")
col3.metric("CO₂e evitado por electricidad", f"{co2e_electricidad_dia:,.2f} t/día")
col4.metric("Potencial anual estimado", f"{co2e_total_anual:,.2f} t CO₂e/año")

st.divider()

st.header("10. Experiencias peruanas de biodigestión")

st.write(
    "Se presentan experiencias académicas y proyectos "
    "desarrollados en el Perú relacionados con la producción "
    "de biogás y el aprovechamiento de residuos orgánicos."
)

caso = st.selectbox(
    "Selecciona una experiencia peruana",
    [
        "Camal Municipal de Jaén - Cajamarca",
        "Cochopampa - Chota",
        "Cieneguilla - Lima"
    ],
    key="caso_peru"
)

casos = {
    "Camal Municipal de Jaén - Cajamarca": """
    **Tipo de experiencia:** Diseño propuesto de un sistema de biodigestores.
    - **Residuos estimados:** 646.5 kg/día de residuos orgánicos.
    - **Tecnología propuesta:** Tres reactores tubulares en serie/paralelo.
    - **Biogás estimado:** 18.91 m³/día.
    - **Aplicación:** Aprovechamiento energético térmico para las operaciones del camal.
    - **Nota académica:** Corresponde a una propuesta de ingeniería desarrollada en una investigación universitaria, no a una planta comercial en operación.
    """,
    "Cochopampa - Chota": """
    **Tipo de experiencia:** Implementación a pequeña escala en zona rural (Cajamarca).
    - **Sustrato principal:** Estiércol de cuy y otros animales menores.
    - **Tecnología utilizada:** Biodigestor prefabricado de 750 litros (0.75 m³).
    - **Productos obtenidos:** Biogás para uso doméstico y biol fertilizante.
    - **Aplicación:** Demostración de economía circular rural y manejo sanitario de excretas.
    """,
    "Cieneguilla - Lima": """
    **Tipo de experiencia:** Proyecto de investigación y extensión universitaria (UNALM).
    - **Institución:** Universidad Nacional Agraria La Molina.
    - **Tecnología utilizada:** Biodigestores anaerobios adaptados a residuos agropecuarios y orgánicos.
    - **Aplicación:** Producción de biogás para cocción de alimentos y aprovechamiento del biol como biofertilizante en parcelas agrícolas.
    """
}

st.info(casos[caso])

st.divider()

st.header("11. Aprovechamiento y manejo del digestato")

st.write(
    "El digestato es el efluente estabilizado resultante de la digestión anaerobia. "
    "Rico en nutrientes (nitrógeno, fósforo y potasio), puede valorizarse en agricultura "
    "previo tratamiento y control de calidad ambiental."
)

uso_digestato = st.selectbox(
    "Selecciona una aplicación o etapa de manejo del digestato",
    [
        "Separación de fases (líquida y sólida)",
        "Biofertilizante líquido (Biol)",
        "Mejorador de suelos / Compostaje (Fracción sólida)",
        "Controles ambientales y sanitarios obligatorios"
    ],
    key="uso_digestato"
)

digestato_info = {
    "Separación de fases (líquida y sólida)": """
    **Acondicionamiento primario:**
    Mediante decantación, filtros prensa o tamices se separa el digestato crudo en dos subproductos:
    - **Fracción líquida (biol):** Concentra nutrientes solubles de rápida absorción para fertirriego.
    - **Fracción sólida (biosólido):** Rica en materia orgánica fibrosa, ideal para compostaje posterior.
    """,
    "Biofertilizante líquido (Biol)": """
    **Uso agrícola en cultivos locales:**
    - Aporta nitrógeno amoniacal, fósforo, potasio y fitohormonas naturales.
    - Mejora la actividad microbiana del suelo y reduce la dependencia de fertilizantes sintéticos en la agricultura de Huanta.
    """,
    "Mejorador de suelos / Compostaje (Fracción sólida)": """
    **Estabilización aeróbica complementaria:**
    - La fracción sólida se somete a maduración aeróbica (compostaje) para reducir humedad, eliminar compuestos fitotóxicos y estabilizar la materia orgánica.
    - Se emplea en recuperación de suelos degradados, viveros municipales y áreas verdes.
    """,
    "Controles ambientales y sanitarios obligatorios": """
    **Garantía de inocuidad (D.S. 001-2022-MINAM y normativa sanitaria):**
    - **Control microbiológico:** Verificación de ausencia de patógenos (*Salmonella*, coliformes termotolerantes y huevos de helmintos).
    - **Control físico-químico:** Monitoreo de pH, conductividad eléctrica, relación C/N y metales pesados antes de su aplicación al suelo.
    """
}

st.success(digestato_info[uso_digestato])

st.divider()

st.header("12. Evaluación económica y rentabilidad (20 años)")
st.write(
    "Estima la inversión inicial (CAPEX), costos operativos (OPEX), "
    "ingresos anuales y los indicadores financieros del proyecto (VAN, TIR y PRI)."
)

# Potencia instalada estimada (22 h/día de operación del motogenerador)
potencia_kw = electricidad_bruta / 22.0
digestato_t_anual = max(0.0, ((residuos_aprovechables - biogas_m3_dia * 1.15) * 365) / 1000.0)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Ingresos unitarios")
    tarifa_elec = st.number_input(
        "Tarifa eléctrica ($/kWh)",
        min_value=0.0,
        value=0.095,
        step=0.005,
        format="%.3f",
        key="tarifa_elec"
    )
    tipping_fee = st.number_input(
        "Disposición evitada / Tipping Fee ($/t FORSU)",
        min_value=0.0,
        value=18.0,
        step=1.0,
        key="tipping_fee"
    )
    precio_fert = st.number_input(
        "Precio biofertilizante / digestato ($/t)",
        min_value=0.0,
        value=25.0,
        step=1.0,
        key="precio_fert"
    )
    bono_co2 = st.number_input(
        "Bono de carbono ($/t CO₂eq)",
        min_value=0.0,
        value=12.0,
        step=1.0,
        key="bono_co2"
    )

with col2:
    st.subheader("Costos de inversión y tasa de descuento")
    costo_dig_m3 = st.number_input(
        "Costo unitario del digestor ($/m³)",
        min_value=0.0,
        value=420.0,
        step=10.0,
        key="costo_dig_m3"
    )
    costo_chp_kw = st.number_input(
        "Costo unitario del motogenerador ($/kW)",
        min_value=0.0,
        value=1350.0,
        step=50.0,
        key="costo_chp_kw"
    )
    wacc_pct = st.slider(
        "Tasa de descuento WACC (%)",
        min_value=4.0,
        max_value=18.0,
        value=12.0,
        step=0.5,
        key="wacc_pct"
    )

# Cálculos económicos (horizonte de 20 años)
inv_dig = volumen_diseno * costo_dig_m3
inv_chp = potencia_kw * costo_chp_kw
inv_pre = (residuos_aprovechables / 1000.0) * 3800.0
inv_otr = (inv_dig + inv_chp) * 0.16

capex = inv_dig + inv_chp + inv_pre + inv_otr
opex = capex * 0.045

ing_elec = (electricidad_neta * 365.0) * tarifa_elec
ing_tip = ((residuos_aprovechables * 365.0) / 1000.0) * tipping_fee
ing_fert = digestato_t_anual * precio_fert
ing_co2 = co2e_total_anual * bono_co2

ing_tot = ing_elec + ing_tip + ing_fert + ing_co2
flujo_neto = ing_tot - opex

wacc = wacc_pct / 100.0
flujos = [-capex] + [flujo_neto] * 20
van = sum(f / ((1 + wacc) ** t) for t, f in enumerate(flujos))

# Cálculo de TIR
tir = 0.0
if capex > 0 and flujo_neto > 0 and flujo_neto * 20 > capex:
    lo, hi = -0.5, 2.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if sum(f / ((1 + mid) ** t) for t, f in enumerate(flujos)) > 0:
            lo = mid
        else:
            hi = mid
    tir = ((lo + hi) / 2) * 100

pri = capex / flujo_neto if flujo_neto > 0 else 0.0

st.subheader("Indicadores financieros del proyecto")

e1, e2, e3 = st.columns(3)
e1.metric("Inversión Total (CAPEX)", f"${capex:,.2f} USD")
e2.metric("Costos Operativos (OPEX)", f"${opex:,.2f} USD/año")
e3.metric("Beneficios Totales Anuales", f"${ing_tot:,.2f} USD/año")

e4, e5, e6 = st.columns(3)
e4.metric("Valor Actual Neto (VAN)", f"${van:,.2f} USD")
e5.metric("Tasa Interna de Retorno (TIR)", f"{tir:.2f} %")
e6.metric("Periodo de Recuperación (PRI)", f"{pri:.2f} años" if pri > 0 else "No recupera")

if van > 0:
    st.success("El proyecto es económicamente viable (VAN > 0 y TIR superior a la tasa de descuento).")
elif capex > 0:
    st.warning("Con los parámetros actuales el VAN es negativo. Ajusta las tarifas o la escala del proyecto.")

st.divider()

st.header("13. Equivalencia en Soles (S/) y Gráficos Financieros")

tipo_cambio = st.number_input(
    "Tipo de cambio referencial (S/ por 1 USD)",
    min_value=1.0,
    max_value=10.0,
    value=3.75,
    step=0.05,
    key="tipo_cambio"
)

s1, s2, s3, s4 = st.columns(4)
s1.metric("CAPEX (Soles)", f"S/ {capex * tipo_cambio:,.2f}")
s2.metric("OPEX Anual (Soles)", f"S/ {opex * tipo_cambio:,.2f}")
s3.metric("Ingresos Anuales (Soles)", f"S/ {ing_tot * tipo_cambio:,.2f}")
s4.metric("VAN a 20 años (Soles)", f"S/ {van * tipo_cambio:,.2f}")

if capex > 0:
    import matplotlib.pyplot as plt
    import numpy as np

    st.subheader("Visualización del flujo de caja e ingresos")

    acum = np.cumsum(flujos)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))

    # Gráfico 1: Flujo de caja acumulado en 20 años
    colores = ['#e76f51' if val < 0 else '#2a9d8f' for val in acum]
    ax1.bar(range(21), (acum * tipo_cambio) / 1000.0, color=colores)
    ax1.axhline(0, color='black', lw=1)
    ax1.set_title("Flujo de Caja Acumulado (Miles de Soles S/)")
    ax1.set_xlabel("Año del proyecto")
    ax1.set_ylabel("Miles de S/")
    ax1.grid(True, axis='y', linestyle='--', alpha=0.5)

    # Gráfico 2: Composición de ingresos anuales
    etiquetas_ing = ['Electricidad', 'Tipping Fee', 'Biofertilizante', 'Bonos CO₂']
    valores_ing = [
        (ing_elec * tipo_cambio) / 1000.0,
        (ing_tip * tipo_cambio) / 1000.0,
        (ing_fert * tipo_cambio) / 1000.0,
        (ing_co2 * tipo_cambio) / 1000.0
    ]
    ax2.barh(etiquetas_ing, valores_ing, color=['#0f4c5c', '#2a9d8f', '#e9c46a', '#f4a261'])
    ax2.set_title("Ingresos Anuales por Fuente (Miles de Soles S/ año)")
    ax2.set_xlabel("Miles de S/ año")
    ax2.grid(True, axis='x', linestyle='--', alpha=0.5)

    plt.tight_layout()
    st.pyplot(fig)

st.divider()
st.caption(
    "BioHuanta | Universidad Nacional Autónoma de Huanta (UNAH) — "
    "Escuela Profesional de Ingeniería Ambiental | Asignatura: Energías Renovables 2026"
)







