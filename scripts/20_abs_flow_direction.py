# ABS-FLOW-DIRECTION
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import processing
import os
from qgis.core import QgsProject, QgsRasterLayer

# 1. Definir rutas y nombres exactos
carpeta_salida = r"C:\Users\usuario\Desktop\Python Chimborazo\Raster Creados"
ruta_input = os.path.join(carpeta_salida, "FLOW_DIRECTION.tif")
ruta_output = os.path.join(carpeta_salida, "ABS_FLOW_DIRECTION.tif")
nombre_capa = "ABS_FLOW_DIRECTION"

# 2. Ejecutar cálculo de valor absoluto
if os.path.exists(ruta_input):
    print(f"Calculando valor absoluto para: {nombre_capa}...")
    
    processing.run("gdal:rastercalculator", {
        'INPUT_A': ruta_input,
        'BAND_A': 1,
        'FORMULA': 'abs(A)',
        'OUTPUT': ruta_output
    })
    
    # 3. Cargar en QGIS con el nombre exacto solicitado
    if os.path.exists(ruta_output):
        capa_resultado = QgsRasterLayer(ruta_output, nombre_capa)
        QgsProject.instance().addMapLayer(capa_resultado)
        print(f"✓ Éxito: '{nombre_capa}' generado, guardado en carpeta y cargado en QGIS.")
    else:
        print("Error: No se pudo generar el archivo de salida.")
else:
    print(f"Error: No se encuentra 'FLOW_DIRECTION.tif' en {carpeta_salida}. Verifica que el paso anterior finalizó correctamente.")
