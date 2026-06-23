# SOMBRA DEM BURNED
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import processing
import os
from qgis.core import QgsProject, QgsRasterLayer

# 1. Definir rutas y nombres
carpeta_salida = r"C:\Users\usuario\Desktop\Python Chimborazo\Raster Creados"
nombre_archivo_base = "DEM BURNED"
ruta_input = os.path.join(carpeta_salida, f"{nombre_archivo_base}.tif")
ruta_output = os.path.join(carpeta_salida, f"{nombre_archivo_base}_SOMBRA.tif")

# 2. Verificar que el DEM_BURNED exista
if os.path.exists(ruta_input):
    print(f"Generando sombreado para: {nombre_archivo_base}...")
    
    # 3. Ejecutar algoritmo de Hillshade
    processing.run("gdal:hillshade", {
        'INPUT': ruta_input,
        'BAND': 1,
        'AZIMUTH': 315,
        'VE_ANGLE': 45,
        'OUTPUT': ruta_output
    })
    
    # 4. Cargar el resultado al proyecto con nombre consistente
    if os.path.exists(ruta_output):
        nombre_capa = f"{nombre_archivo_base} - SOMBRA"
        QgsProject.instance().addMapLayer(QgsRasterLayer(ruta_output, nombre_capa))
        print(f"¡Éxito! '{nombre_capa}' generado y cargado.")
    else:
        print("Error: No se pudo generar el archivo de sombra.")
else:
    print(f"Error: No se encuentra el archivo {ruta_input}. Asegúrate de que el proceso anterior terminó bien.")
