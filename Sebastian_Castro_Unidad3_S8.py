#Tarea semana 8 - Sebastián Castro

#carga librerías
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px


#carga fuente datos
data = pd.read_excel("dataset_set_A_aguas_residuales.xlsx")

# Exploración
print(data.head())
print(data.info())
print(data.describe())
print(data.isnull().sum())

# Relación DBO entrada y salida
sns.scatterplot(data=data, x="DBO_entrada_mg_L", y="DBO_salida_mg_L", hue="planta")
plt.title("Relación DBO entrada / salida por planta")
plt.show()

# Dashboard exploratorio
fig = px.box(data, x="planta", y="DBO_salida_mg_L", color="cumplimiento_norma",
             title="Distribución de DBO de salida por planta")
fig.show()


#Uso en notebook
    
from funciones_analisis import cargar_datos, limpiar_datos, generar_reporte_operaciones, generar_reporte_ambiental

df = cargar_datos("dataset_set_A_aguas_residuales.xlsx")
df = limpiar_datos(df)
generar_reporte_operaciones(df)
generar_reporte_ambiental(df)
