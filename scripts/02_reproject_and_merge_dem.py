# REPROYECTAR Y UNIR
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import processing
import os
from qgis.core import QgsProject, QgsMapLayerType

# --- CONFIGURACIÓN ---
usuario = "usuario" # Asegúrate de que este sea tu usuario real
ruta_destino = f"C:/Users/{usuario}/Desktop/Python chimborazo/RASTER CREADOS"

if not os.path.exists(ruta_destino):
    os.makedirs(ruta_destino)

# --- PROCESO ---
capas = QgsProject.instance().mapLayers().values()
lista_reproyectados = []

print("Iniciando procesamiento...")

for capa in capas:
    # Ignorar Google Hybrid y cualquier capa que no sea RÁSTER
    if capa.type() == QgsMapLayerType.RasterLayer and "Google" not in capa.name():
        nombre = capa.name()
        ruta_salida = os.path.join(ruta_destino, f"REPROYECTADO_{nombre}.tif")
        
        print(f"Reproyectando: {nombre}...")
        processing.run("gdal:warpreproject", {
            'INPUT': capa,
            'TARGET_CRS': 'EPSG:32717',
            'OUTPUT': ruta_salida
        })
        lista_reproyectados.append(ruta_salida)

# --- UNIÓN (MERGE) ---
if lista_reproyectados:
    archivo_unido = os.path.join(ruta_destino, "DEM-REPROYECTADO-UNIDO.tif")
    print("Uniendo archivos...")
    
    processing.run("gdal:merge", {
        'INPUT': lista_reproyectados,
        'OUTPUT': archivo_unido
    })
    
    # Cargar el resultado al proyecto
    iface.addRasterLayer(archivo_unido, " DEM-REPROYECTADO-UNIDO ")
    print(f"¡Listo! Archivo unido guardado en: {archivo_unido}")
else:
    print("No se encontraron capas ráster para procesar.")
