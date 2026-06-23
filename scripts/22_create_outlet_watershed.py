# CREACION DE SUB CUENCAS
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import processing
import os
from qgis.core import QgsProject, QgsRasterLayer

# 1. Definir rutas y nombres
carpeta_salida = r"C:\Users\usuario\Desktop\Python Chimborazo\Raster Creados"
ruta_input_dir = os.path.join(carpeta_salida, "ABS_FLOW_DIRECTION.tif")
ruta_output = os.path.join(carpeta_salida, "CUENCA_ANALISIS.tif")
nombre_capa = "CUENCA_ANALISIS"

# 2. Coordenadas precisas del punto de salida (Outlet)
x_outlet = 776710.812
y_outlet = 9837143.214

# 3. Ejecutar algoritmo
if os.path.exists(ruta_input_dir):
    print(f"Delimitando cuenca con outlet en {x_outlet}, {y_outlet}...")
    
    coords = f"{x_outlet},{y_outlet}"
    
    processing.run("grass7:r.water.outlet", {
        'input': ruta_input_dir,
        'coordinates': coords,
        'output': ruta_output
    })
    
    # 4. Cargar en QGIS
    if os.path.exists(ruta_output):
        capa_cuenca = QgsRasterLayer(ruta_output, nombre_capa)
        QgsProject.instance().addMapLayer(capa_cuenca)
        print(f"✓ Éxito: '{nombre_capa}' generado y cargado en el proyecto.")
    else:
        print("Error: No se pudo generar la cuenca. Revisa las coordenadas.")
else:
    print(f"Error: No se encuentra 'ABS_FLOW_DIRECTION.tif' en {carpeta_salida}.")

