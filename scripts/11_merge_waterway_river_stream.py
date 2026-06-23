# UNE WATERWAY RIVER Y STREAM
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import processing
import os
from qgis.core import QgsProject, QgsVectorLayer

# 1. Ruta exacta (Asegúrate de que 'Shape Creados' esté escrito exactamente así)
carpeta_destino = r"C:\Users\usuario\Desktop\Python Chimborazo\Shape Creados"
ruta_salida = os.path.join(carpeta_destino, "RIOS_UNIDOS.shp")

# 2. Verificar que las capas existan en QGIS
try:
    layer_river = QgsProject.instance().mapLayersByName("waterway_river")[0]
    layer_stream = QgsProject.instance().mapLayersByName("waterway_stream")[0]

    # 3. Parámetros de unión
    parametros = {
        'LAYERS': [layer_river, layer_stream],
        'CRS': 'EPSG:32717',
        'OUTPUT': ruta_salida
    }

    # 4. Ejecutar unión
    print("Uniendo capas...")
    processing.run("native:mergevectorlayers", parametros)

    # 5. Cargar resultado
    if os.path.exists(ruta_salida):
        nueva_capa = QgsVectorLayer(ruta_salida, "RIOS_UNIDOS", "ogr")
        QgsProject.instance().addMapLayer(nueva_capa)
        print("Éxito: Capa 'RIOS_UNIDOS' creada y cargada.")
    else:
        print(f"Error: No se pudo crear el archivo en {ruta_salida}. Revisa el nombre de la carpeta.")

except IndexError:
    print("Error: Asegúrate de que 'waterway_river' y 'waterway_stream' estén cargadas.")
except Exception as e:
    print(f"Error inesperado: {e}")
