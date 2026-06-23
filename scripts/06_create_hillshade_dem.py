# MAPA DE SOMBRAS
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import processing
from qgis.core import QgsProject, QgsRasterLayer
import os

# 1. Configuración de nombres y rutas
layer_name = "DEM-TRADUCIDO-RELLENADO"
output_folder = r"C:\Users\usuario\Desktop\Python Chimborazo\Raster Creados"
output_filename = "DEM-RELLENADO-SOMBRA.tif"
output_path = os.path.join(output_folder, output_filename)

# 2. Localizar la capa de entrada
layers = QgsProject.instance().mapLayersByName(layer_name)

if layers:
    input_layer = layers[0]
    
    # 3. Configuración del procesamiento (Hillshade)
    # azimuth=315 y altitude=45 son los estándares por defecto en QGIS
    params = {
        'INPUT': input_layer,
        'BAND': 1,
        'Z_FACTOR': 1.0,
        'AZIMUTH': 315.0,
        'ALTITUDE': 45.0,
        'OUTPUT': output_path
    }
    
    print("Generando mapa de sombras... por favor espera.")
    
    # 4. Ejecutar el algoritmo de procesamiento
    result = processing.run("gdal:hillshade", params)
    
    # 5. Cargar el resultado al proyecto
    if os.path.exists(output_path):
        hillshade_layer = QgsRasterLayer(output_path, "DEM-RELLENADO-SOMBRA")
        if hillshade_layer.isValid():
            QgsProject.instance().addMapLayer(hillshade_layer)
            print(f"Mapa de sombras creado exitosamente en: {output_path}")
        else:
            print("Error: No se pudo cargar la capa resultante.")
    else:
        print("Error: El archivo de salida no fue creado.")
else:
    print(f"Error: No se encontró la capa '{layer_name}'.")
