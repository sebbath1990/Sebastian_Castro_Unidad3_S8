#Ejemplo de funciones externas

import pandas as pd

def cargar_datos(ruta):
    return pd.read_excel(ruta)

def limpiar_datos(df):
    return df.dropna()

def generar_reporte_operaciones(df):
    cols = ["fecha_registro","planta","caudal_entrada_m3_d","DBO_entrada_mg_L",
            "DBO_salida_mg_L","energia_aeracion_kWh","lodos_generados_kg_d"]
    df[cols].to_excel("reporte_operaciones.xlsx", index=False)

def generar_reporte_ambiental(df):
    cols = ["fecha_registro","planta","DBO_salida_mg_L","cumplimiento_norma"]
    df[cols].to_excel("reporte_ambiental.xlsx", index=False)
