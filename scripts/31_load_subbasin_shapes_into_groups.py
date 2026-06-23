# CLASIFICA LOS SHAPE DE SUB BASIN
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

from qgis.core import QgsProject, QgsVectorLayer
import os

ruta_carpeta = r"C:\Users\usuario\Desktop\Python Chimborazo\Shape Creados"
root = QgsProject.instance().layerTreeRoot()
grupo_subcuencas = root.findGroup("SUBCUENCAS")

if grupo_subcuencas:
    for i in range(1, 47):
        nombre_archivo = f"SB-{i}.shp"
        ruta_archivo = os.path.join(ruta_carpeta, nombre_archivo)
        
        if os.path.exists(ruta_archivo):
            # Cargar la capa
            layer = QgsVectorLayer(ruta_archivo, f"SB-{i}", "ogr")
            if layer.isValid():
                QgsProject.instance().addMapLayer(layer, False)
                
                # Buscar el grupo SB-i específico y meter la capa ahí
                grupo_sb = grupo_subcuencas.findGroup(f"SB-{i}")
                if grupo_sb:
                    grupo_sb.addLayer(layer)
                    print(f"✅ Capa {nombre_archivo} cargada en grupo SB-{i}")
else:
    print("❌ No encuentro el grupo 'SUBCUENCAS'. Asegúrate de que exista.")
