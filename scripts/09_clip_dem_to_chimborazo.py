# CORTA EL DEM RELLENADO A CHIMBORAZO
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import processing
import os

# 1. Definir la ruta de salida
output_dir = r"C:\Users\usuario\Desktop\Python Chimborazo\Raster Creados"
output_path = os.path.join(output_dir, "DEM_Chimborazo.tif")

# Crear la carpeta si no existe
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# 2. Definir las capas
# Asegúrate de que los nombres coincidan exactamente con tu Panel de Capas
input_layer = QgsProject.instance().mapLayersByName('DEM-TRADUCIDO-RELLENADO')[0]
mask_layer = QgsProject.instance().mapLayersByName('chimborazo')[0]

# 3. Ejecutar el algoritmo de recorte
processing.run("gdal:cliprasterbymasklayer", {
    'INPUT': input_layer,
    'MASK': mask_layer,
    'NODATA': -9999,
    'ALPHA_BAND': False,
    'CROP_TO_CUTLINE': True,
    'KEEP_RESOLUTION': True,
    'OUTPUT': output_path
})

# 4. Cargar el resultado al proyecto
iface.addRasterLayer(output_path, "DEM_Chimborazo")
print(f"Recorte finalizado. Guardado en: {output_path}")
