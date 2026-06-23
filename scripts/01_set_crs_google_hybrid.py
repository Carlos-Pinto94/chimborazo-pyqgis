# GEOREFERENCIACIÓN Y GOOGLE HYBRID
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import os
from qgis.core import QgsProject, QgsCoordinateReferenceSystem, QgsRasterLayer
import processing

# 1. Configurar el SRC a EPSG:32717 (WGS 84 / UTM zone 17S)
project = QgsProject.instance()
crs = QgsCoordinateReferenceSystem("EPSG:32717")

if crs.isValid():
    project.setCrs(crs)
    print("SRC configurado a EPSG:32717")

# 2. Añadir la capa de Google Hybrid mediante QuickMapServices
# La URI depende del nombre del servicio en el complemento QMS
uri = "type=xyz&url=https://mt1.google.com/vt/lyrs%3Dy%26x%3D%7Bx%7D%26y%3D%7By%7D%26z%3D%7Bz%7D&zmax=19&zmin=0"
layer = QgsRasterLayer(uri, "Google Hybrid", "wms")

if layer.isValid():
    project.addMapLayer(layer)
    # 3. Restablecer el SRC a 32717 nuevamente por si cambió al añadir la capa
    project.setCrs(crs)
    print("Google Hybrid añadido y SRC verificado/restablecido a EPSG:32717")
else:
    print("Error: No se pudo cargar Google Hybrid. Asegúrate de tener QuickMapServices instalado.")
