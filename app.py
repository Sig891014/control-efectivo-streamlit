# Importamos las librerías necesarias
import streamlit as st
import pandas as pd
from datetime import datetime
import os

# Configuración de la página
st.set_page_config(page_title="Control de Efectivo", layout="centered")
st.title("💰 Control de Dinero en Efectivo")

# Nombre del archivo donde se guardarán los datos
CSV_FILE = "movimientos.csv"

# Función para cargar los datos existentes
def cargar_datos():
    if os.path.exists(CSV_FILE):
        return pd.read_csv(CSV_FILE)
    else:
        return pd.DataFrame(columns=["Fecha", "Tipo", "Monto", "Descripción"])

# Función para guardar un nuevo movimiento
def guardar_dato(fecha, tipo, monto, descripcion):
    nuevo = pd.DataFrame([[fecha, tipo, monto, descripcion]], columns=["Fecha", "Tipo", "Monto", "Descripción"])
    datos = cargar_datos()
    datos = pd.concat([datos, nuevo], ignore_index=True)
    datos.to_csv(CSV_FILE, index=False)

# Función para calcular el saldo actual
def calcular_saldo(datos):
    ingresos = datos[datos["Tipo"] == "Ingreso"]["Monto"].sum()
    gastos = datos[datos["Tipo"] == "Gasto"]["Monto"].sum()
    return ingresos - gastos

# Formulario para ingresar datos
with st.form("formulario"):
    fecha = st.date_input("Fecha", value=datetime.today())
    tipo = st.selectbox("Tipo de movimiento", ["Ingreso", "Gasto"])
    monto = st.number_input("Monto", min_value=0.0, format="%.2f")
    descripcion = st.text_input("Descripción")
    enviar = st.form_submit_button("Guardar movimiento")

    if enviar:
        guardar_dato(fecha, tipo, monto, descripcion)
        st.success("✅ Movimiento guardado correctamente.")

# Mostrar historial y saldo
datos = cargar_datos()
if not datos.empty:
    datos["Monto"] = datos["Monto"].astype(float)
    st.subheader("📈 Historial de movimientos")
    st.dataframe(datos)

    saldo = calcular_saldo(datos)
    st.subheader(f"💵 Saldo actual: ${saldo:,.2f}")
else:
    st.info("Aún no hay movimientos registrados.")
