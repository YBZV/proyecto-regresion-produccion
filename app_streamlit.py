import streamlit as st
import pandas as pd
import joblib

# Cargar modelo
modelo = joblib.load(
    "modelo_produccion.joblib"
)

# Título
st.title(
    "Predicción de Producción Registral"
)

st.write(
    "Modelo Random Forest Regressor"
)

# Sidebar
st.sidebar.header(
    "Datos de Entrada"
)

# Oficina
oficina = st.sidebar.selectbox(
    "Oficina",
    [
        "OFICINA001",
        "OFICINA002",
        "OFICINA003",
        "OFICINA004",
        "OFICINA005"
    ]
)

# Año
anio = st.sidebar.selectbox(
    "Año",
    [2024, 2025, 2026]
)

# Mes
mes = st.sidebar.slider(
    "Mes",
    1,
    12,
    1
)

# Servidor
servidor = st.sidebar.selectbox(
    "Servidor",
    [
        "ASIST005",
        "ASIST015",
        "ASIST019",
        "REG002",
        "REG003",
        "REG016",
        "REG020",
        "REG025"
    ]
)

# Botón
if st.button("Predecir"):

    datos = pd.DataFrame(
        {
            "AÑO": [anio],
            "MES": [mes],
            "OFICINAS": [oficina],
            "SERVIDOR": [servidor]
        }
    )

    prediccion = modelo.predict(
        datos
    )

    st.success(
        f"Producción estimada: {prediccion[0]:.0f} títulos"
    )
