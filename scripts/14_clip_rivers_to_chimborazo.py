# RIOS LIMPIOS
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import processing
from qgis.core import QgsProject, QgsVectorLayer
import os

# 1. Nombres exactos tal como aparecen en tu panel de capas
nombre_rios = "RIOS_UNIDOS"
nombre_cuenca = "chimborazo" 
carpeta_destino = r"C:\Users\usuario\Desktop\Python Chimborazo\Shape Creados"
ruta_final = os.path.join(carpeta_destino, "RIOS_LIMPIOS.shp")

# 2. Obtener las capas por sus nombres exactos
layers_rios = QgsProject.instance().mapLayersByName(nombre_rios)
layers_cuenca = QgsProject.instance().mapLayersByName(nombre_cuenca)

if layers_rios and layers_cuenca:
    print("Recortando ríos al límite de la cuenca...")
    # 3. Recortar (Clip)
    processing.run("native:clip", {
        'INPUT': layers_rios[0],
        'OVERLAY': layers_cuenca[0],
        'OUTPUT': ruta_final
    })
    
    # 4. Cargar el resultado
    if os.path.exists(ruta_final):
        capa_final = QgsVectorLayer(ruta_final, "RIOS_LIMPIOS", "ogr")
        QgsProject.instance().addMapLayer(capa_final)
        print("Éxito: Capa 'RIOS_LIMPIOS' creada y cargada.")
    else:
        print("Error: No se generó el archivo.")
else:
    print(f"Error: Asegúrate de que las capas '{nombre_rios}' y '{nombre_cuenca}' estén cargadas.")
