# GUARDA SOLO CHIMBORAZO
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import os
from qgis.core import QgsVectorFileWriter, QgsProject

# 1. Definir la ruta de destino
output_dir = r"C:\Users\usuario\Desktop\Python Chimborazo\Shape Creados"
output_path = os.path.join(output_dir, "chimborazo.shp")

# 2. Asegurar que la carpeta exista
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# 3. Obtener la capa activa
layer = iface.activeLayer()

# 4. Verificar si hay selección y exportar
if layer and layer.selectedFeatureCount() > 0:
    error, _ = QgsVectorFileWriter.writeAsVectorFormat(
        layer, 
        output_path, 
        "UTF-8", 
        layer.crs(), 
        "ESRI Shapefile", 
        onlySelected=True
    )
    
    if error == QgsVectorFileWriter.NoError:
        print(f"Éxito: Chimborazo exportado en {output_path}")
        # Cargar la nueva capa en el panel de capas de QGIS
        iface.addVectorLayer(output_path, "chimborazo", "ogr")
    else:
        print(f"Error al exportar: {error}")
else:
    print("Error: No se ha seleccionado ningún objeto. Por favor, selecciona la provincia de Chimborazo primero.")
