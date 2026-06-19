"""
Dashboard de notas 5to año
Autor: Caterina Alva
Descripción: Combina planillas de notas de 2025 y 2026 y genera visualizaciones interactivas con Dash.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

from dash import Dash, html, dcc
from dash.dependencies import Input, Output

##############################################
# CARGA DE DATOS
##############################################

# Ajusta la ruta según dónde estén tus archivos
notas2025 = pd.read_excel(r"C:\Users\Usuario\OneDrive\Escritorio\Dashboard_Notas_5to2da\datos\Planilla_notas_5to_2025.xls")
notas2026 = pd.read_excel(r"C:\Users\Usuario\OneDrive\Escritorio\Dashboard_Notas_5to2da\datos\Planilla_notas_5to_2026.xls")

# Agregar columna Año
notas2025["Año"] = 2025
notas2026["Año"] = 2026

# Unir ambas tablas

##############################################
# DASHBOARD
##############################################

app = Dash(__name__)
df = pd.concat([notas2025,notas2026])
app.layout = html.Div([
    html.H1("Dashboard de Notas 5to Año"),
    dcc.Dropdown(
        id="año-dropdown",
        options=[{"label": str(a), "value": a} for a in df["Año"].unique()],
        value=2025
    ),
    dcc.Graph(id="grafico-notas")
])

@app.callback(
    Output("grafico-notas", "figure"),
    Input("año-dropdown", "value")
)
def actualizar_grafico(año):
    dff = df[df["Año"] == año]
    fig = px.histogram(dff, x="Acreditación Aprendizaje Prioritario", title=f"Distribución de notas {año}")
    return fig

if __name__ == "__main__":
    app.run(debug=True)

