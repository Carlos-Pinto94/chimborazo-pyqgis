# FILL NO DATA
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import processing
import os

# 1. Definir rutas
base_path = "C:/Users/usuario/Desktop/Python Chimborazo/Raster Creados"
input_path = os.path.join(base_path, "DEM-REPROYECTADO-UNIDO.tif")
output_path = os.path.join(base_path, "DEM-REP-UNI-RELLENADO.tif")

# 2. Verificar si el archivo existe
if os.path.exists(input_path):
    print("Iniciando proceso de relleno...")
    
    # 3. Llamar a la herramienta de QGIS (gdal:fillnodata)
    # Esto asegura que el resultado aparezca en QGIS y se guarde en disco
    processing.run("gdal:fillnodata", {
        'INPUT': input_path,
        'BAND': 1,
        'DISTANCE': 300,
        'ITERATIONS': 3,
        'OUTPUT': output_path
    })
    
    # 4. Cargar el resultado en el proyecto de QGIS
    iface.addRasterLayer(output_path, "DEM-REP-UNI-RELLENADO")
    print(f"¡Éxito! Archivo creado y cargado: {output_path}")
else:
    print(f"Error: No se encuentra el archivo original en: {input_path}")
