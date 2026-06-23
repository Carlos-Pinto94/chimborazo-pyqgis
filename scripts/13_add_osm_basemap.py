# OPENSTREETMAP desde QuickMapServices
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

from qgis.core import QgsProject, QgsRasterLayer

# URL de servicio de OSM Standard (provista por QuickMapServices)
osm_url = "type=xyz&url=https://tile.openstreetmap.org/{z}/{x}/{y}.png&zmax=19&zmin=0"
osm_layer = QgsRasterLayer(osm_url, "OSM Standard", "wms")

if osm_layer.isValid():
    QgsProject.instance().addMapLayer(osm_layer)
    print("Capa 'OSM Standard' añadida correctamente.")
else:
    print("Error al cargar la capa. Asegúrate de tener conexión a internet.")
