# DEM SUB BASSIN CORTADO A SHAPE
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import processing
import os
from qgis.core import QgsProject, QgsVectorLayer

# 1. Definir rutas
carpeta_base = r"C:\Users\usuario\Desktop\Python Chimborazo"
carpeta_raster = os.path.join(carpeta_base, "Raster Creados")
carpeta_shapes = os.path.join(carpeta_base, "Shape Creados")

# 2. Definir archivos
ruta_input = os.path.join(carpeta_raster, "DEM_SUBCUENCAS_CORTADAS.tif")
ruta_output = os.path.join(carpeta_shapes, "CUENCA_SHAPE_VALIDO.shp")

# 3. Verificar que el ráster exista
if os.path.exists(ruta_input):
    print("🚀 Convirtiendo ráster a vector (tipo área)...")
    
    # 4. Ejecutar r.to.vect con feature=0 (para áreas/polígonos)
    processing.run("grass7:r.to.vect", {
        'input': ruta_input,
        'feature': 0,    # 0 = area, 1 = line
        'output': ruta_output
    })
    
    # 5. Cargar en QGIS
    if os.path.exists(ruta_output):
        capa_vector = QgsVectorLayer(ruta_output, "CUENCA_SHAPE_VALIDO", "ogr")
        QgsProject.instance().addMapLayer(capa_vector)
        print("✓ ¡Éxito! 'CUENCA_SHAPE_VALIDO' generado y cargado correctamente.")
    else:
        print("❌ Error: No se pudo generar el archivo vectorial.")
else:
    print(f"❌ Error: No se encuentra '{ruta_input}'. Verifica que el ráster exista.")
