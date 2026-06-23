# MAPA DE SOMBRAS A CHIMBORAZO
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import processing
import os

# 1. Definir rutas
output_dir = r"C:\Users\usuario\Desktop\Python Chimborazo\Raster Creados"
output_path_sombra = os.path.join(output_dir, "DEM_Chimborazo -Sombra.tif")

# 2. Definir la capa de entrada (el DEM que acabamos de recortar)
input_dem = QgsProject.instance().mapLayersByName('DEM_Chimborazo')[0]

# 3. Ejecutar el algoritmo de Hillshade (Mapa de sombras)
# Se utilizan parámetros estándar: Azimut 315 y Altitud 45
processing.run("gdal:hillshade", {
    'INPUT': input_dem,
    'BAND': 1,
    'AZIMUTH': 315,
    'ALTITUDE': 45,
    'MULTIDIRECTIONAL': False,
    'Z_FACTOR': 1,
    'SCALE': 1,
    'OUTPUT': output_path_sombra
})

# 4. Cargar el resultado al proyecto
iface.addRasterLayer(output_path_sombra, "DEM_Chimborazo -Sombra")
print(f"Mapa de sombras creado con éxito en: {output_path_sombra}")
