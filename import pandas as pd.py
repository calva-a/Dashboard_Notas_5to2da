import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns
import plotly.express as px
from dash import Dash, html, dcc

#Leer planilla 2025
notas2025 = pd.read_excel("Planilla general de notas 5to 2da 2025.xlsx")
#Leer planilla 2026
notas2026 = pd.read_excel("Planilla general de notas 5to 2da 2026.xlsx")

#Inicializar Dash
app = Dash(__name__)

# Diseño de la página
app.layout = html.Div([
    html.H1("Dashboard de Notas - 5to 2da"),
    html.P("Los datos se han cargado correctamente.")
])

#Ejecutar el servidor
if __name__ == '__main__':
    app.run_server(debug=True)
    