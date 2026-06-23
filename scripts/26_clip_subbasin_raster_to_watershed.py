# CORTAR DEM SUB_BASSIN
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import processing
import os
from qgis.core import QgsProject, QgsRasterLayer

# 1. Rutas configuradas según tus carpetas
carpeta_base = r"C:\Users\usuario\Desktop\Python Chimborazo"
carpeta_raster = os.path.join(carpeta_base, "Raster Creados")
carpeta_shapes = os.path.join(carpeta_base, "Shape Creados")

# 2. Definición de archivos
# Entrada: SUB_BASSIN (asegúrate de que esté cargado en QGIS)
# Máscara: CUENCA_BASE_SHAPE
ruta_mascara = os.path.join(carpeta_shapes, "CUENCA_BASE_SHAPE.shp")
ruta_salida = os.path.join(carpeta_raster, "DEM_SUBCUENCAS_CORTADAS.tif")

# 3. Buscar la capa de entrada 'SUB_BASSIN' en el proyecto
capas_entrada = QgsProject.instance().mapLayersByName("SUB_BASSIN")

if not capas_entrada:
    print("❌ Error: No se encuentra la capa 'SUB_BASSIN' en el panel de capas.")
else:
    capa_input = capas_entrada[0]
    
    print("🚀 Ejecutando corte de ráster por máscara...")
    
    # 4. Ejecutar algoritmo de GDAL (Warp)
    processing.run("gdal:cliprasterbymasklayer", {
        'INPUT': capa_input,
        'MASK': ruta_mascara,
        'NODATA': -9999,
        'ALPHA_BAND': False,
        'CROP_TO_CUTLINE': True,
        'KEEP_RESOLUTION': True,
        'OUTPUT': ruta_salida
    })
    
    # 5. Cargar resultado en QGIS
    if os.path.exists(ruta_salida):
        capa_resultado = QgsRasterLayer(ruta_salida, "DEM_SUBCUENCAS_CORTADAS")
        QgsProject.instance().addMapLayer(capa_resultado)
        print("✓ ¡Éxito! 'DEM_SUBCUENCAS_CORTADAS' generado y cargado.")
    else:
        print("❌ Error: No se pudo generar el archivo de salida.")
