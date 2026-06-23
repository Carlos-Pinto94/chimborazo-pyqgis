# CORTA CADA SHAPE DE SUB BASIN
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import os
from qgis.core import QgsProject, QgsVectorFileWriter

# 1. Configuración de rutas
ruta_destino = r"C:\Users\usuario\Desktop\Python Chimborazo\Shape Creados"
if not os.path.exists(ruta_destino):
    os.makedirs(ruta_destino)

# 2. Obtener la capa
capa = QgsProject.instance().mapLayersByName("CUENCA_SHAPE_VALIDO")[0]
campo_etiqueta = "Sub_Basin"

# 3. Iterar sobre cada feature (subcuenca)
# Obtenemos todos los features para procesar del 1 al 46
for i in range(1, 47):
    nombre_valor = f"Sub Basin {i}"
    nombre_archivo = f"SB-{i}.shp"
    ruta_completa = os.path.join(ruta_destino, nombre_archivo)
    
    # Seleccionar solo el feature actual
    expresion = f'"{campo_etiqueta}" = \'{nombre_valor}\''
    capa.selectByExpression(expresion)
    
    if capa.selectedFeatureCount() > 0:
        # Exportar la selección
        error, _ = QgsVectorFileWriter.writeAsVectorFormat(
            capa,
            ruta_completa,
            "UTF-8",
            capa.crs(),
            "ESRI Shapefile",
            onlySelected=True
        )
        
        if error == QgsVectorFileWriter.NoError:
            print(f"✅ Exportado: {nombre_archivo}")
        else:
            print(f"❌ Error al exportar {nombre_archivo}")
    else:
        print(f"⚠️ No se encontró: {nombre_valor}")

# Limpiar selección final
capa.removeSelection()
print(f"\n🚀 Proceso finalizado. Todos los archivos están en: {ruta_destino}")
