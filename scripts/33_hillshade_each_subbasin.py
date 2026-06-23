# DEM SOMBRA DE CADA SUB BASSIN
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import os
import processing
from qgis.core import QgsProject, QgsRasterLayer

# --- CONFIGURACIÓN ---
ruta_rasters = r"C:\Users\usuario\Desktop\Python Chimborazo\Raster Creados"
root = QgsProject.instance().layerTreeRoot()

# --- PROCESAMIENTO ---
for i in range(1, 47):
    # Definir nombres y rutas
    nombre_input = f"DEM-SB-{i}.tif"
    nombre_output = f"DEM-SB-{i}-SOMBRA.tif"
    ruta_input = os.path.join(ruta_rasters, nombre_input)
    ruta_output = os.path.join(ruta_rasters, nombre_output)
    
    if os.path.exists(ruta_input):
        # 1. Generar mapa de sombras
        processing.run("gdal:hillshade", {
            'INPUT': ruta_input,
            'BAND': 1,
            'Z_FACTOR': 1,
            'AZIMUTH': 315,
            'ALTITUDE': 45,
            'OUTPUT': ruta_output
        })
        
        # 2. Cargar a QGIS
        raster_sombra = QgsRasterLayer(ruta_output, f"DEM-SB-{i}-SOMBRA")
        if raster_sombra.isValid():
            QgsProject.instance().addMapLayer(raster_sombra, False)
            
            # 3. Organizar en el grupo SB-i correspondiente
            grupo_sb = root.findGroup(f"SB-{i}")
            if grupo_sb:
                grupo_sb.addLayer(raster_sombra)
                print(f"✅ Sombra creada y organizada: {nombre_output}")
    else:
        print(f"⚠️ No se encontró el DEM base: {nombre_input}")

print("\n🚀 Proceso de generación de mapas de sombras finalizado.")
