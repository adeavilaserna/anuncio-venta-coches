import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# Leer los datos del archivo CSV
car_data = pd.read_csv('vehicles_us.csv')

st.header("Datos de Vehículos")