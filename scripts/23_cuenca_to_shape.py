# CUENCA A SHAPE
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import processing
import os
from qgis.core import QgsProject, QgsVectorLayer

# 1. Definir rutas (usando tu estructura de carpetas)
carpeta_base = r"C:\Users\usuario\Desktop\Python Chimborazo"
carpeta_shapes = os.path.join(carpeta_base, "Shape Creados")
ruta_input = os.path.join(carpeta_base, "Raster Creados", "CUENCA_ANALISIS.tif")
ruta_output = os.path.join(carpeta_shapes, "CUENCA_BASE_SHAPE.shp")

# 2. Crear carpeta de destino si no existe
if not os.path.exists(carpeta_shapes):
    os.makedirs(carpeta_shapes)

# 3. Verificar que el archivo fuente exista
if os.path.exists(ruta_input):
    print("Transformando raster a vector (Shapefile)...")
    
    # 4. Ejecutar algoritmo r.to.vect
    processing.run("grass7:r.to.vect", {
        'input': ruta_input,
        'feature': 0, # 0 = área, como indica tu manual
        'output': ruta_output
    })
    
    # 5. Cargar en QGIS con el nombre solicitado
    if os.path.exists(ruta_output):
        nombre_capa = "CUENCA_BASE_SHAPE"
        capa_vectorial = QgsVectorLayer(ruta_output, nombre_capa, "ogr")
        QgsProject.instance().addMapLayer(capa_vectorial)
        print(f"✓ Éxito: '{nombre_capa}' generado, guardado y cargado en el panel.")
    else:
        print("Error: No se pudo generar el archivo vectorial.")
else:
    print(f"Error: No se encontró '{ruta_input}'. Asegúrate de haber completado la delimitación de la cuenca.")
