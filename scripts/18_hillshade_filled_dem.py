# DEM FILLED SOMBRA
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import processing
import os
from qgis.core import QgsProject, QgsRasterLayer
from PyQt5.QtGui import QPainter

# 1. Definir rutas y nombres estrictos
carpeta_salida = r"C:\Users\usuario\Desktop\Python Chimborazo\Raster Creados"
nombre_base = "DEM FILLED"
ruta_input = os.path.join(carpeta_salida, f"{nombre_base}.tif")
# Guardamos en la carpeta con el nombre exacto solicitado
ruta_output = os.path.join(carpeta_salida, f"{nombre_base}_SOMBRA.tif")
nombre_capa_qgis = f"{nombre_base}_SOMBRA"

# 2. Verificar existencia
if os.path.exists(ruta_input):
    print(f"Generando sombreado: {nombre_capa_qgis}...")
    
    # 3. Ejecutar Hillshade
    processing.run("gdal:hillshade", {
        'INPUT': ruta_input,
        'BAND': 1,
        'AZIMUTH': 315,
        'VE_ANGLE': 45,
        'OUTPUT': ruta_output
    })
    
    # 4. Cargar en QGIS con el nombre exacto
    if os.path.exists(ruta_output):
        capa_sombra = QgsRasterLayer(ruta_output, nombre_capa_qgis)
        
        # Aplicar modo Multiplicar para que se vea bien sobre el DEM
        capa_sombra.setBlendMode(QPainter.CompositionMode_Multiply)
        
        QgsProject.instance().addMapLayer(capa_sombra)
        print(f"✓ Éxito: '{nombre_capa_qgis}' guardado y cargado.")
    else:
        print("Error: No se pudo crear el archivo de sombra.")
else:
    print(f"Error: No se encuentra '{ruta_input}'.")
