# DEM FILLED CORTADO PARA CADA SUBCUENCA
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import os
import processing
from qgis.core import QgsProject, QgsRasterLayer

# --- CONFIGURACIÓN ---
ruta_shapes = r"C:\Users\usuario\Desktop\Python Chimborazo\Shape Creados"
ruta_rasters = r"C:\Users\usuario\Desktop\Python Chimborazo\Raster Creados"
nombre_raster_base = "DEM FILLED" 

# Asegurar carpeta de salida
if not os.path.exists(ruta_rasters):
    os.makedirs(ruta_rasters)

# Obtener capa ráster
capas_raster = QgsProject.instance().mapLayersByName(nombre_raster_base)
if not capas_raster:
    print(f"❌ No se encontró la capa '{nombre_raster_base}'.")
else:
    capa_raster = capas_raster[0]
    root = QgsProject.instance().layerTreeRoot()
    grupo_padre = root.findGroup("SUBCUENCAS")

    # --- PROCESAMIENTO BUCLE ---
    for i in range(1, 47):
        nombre_sb = f"SB-{i}"
        nombre_raster_salida = f"DEM-SB-{i}.tif"
        ruta_shp = os.path.join(ruta_shapes, f"{nombre_sb}.shp")
        ruta_tif = os.path.join(ruta_rasters, nombre_raster_salida)
        
        # Verificar que el SHAPE existe antes de intentar recortar
        if os.path.exists(ruta_shp):
            # Ejecutar recorte
            processing.run("gdal:cliprasterbymasklayer", {
                'INPUT': capa_raster,
                'MASK': ruta_shp,
                'NODATA': -9999,
                'ALPHA_BAND': False,
                'CROP_TO_CUTLINE': True,
                'KEEP_RESOLUTION': True,
                'OUTPUT': ruta_tif
            })
            
            # Cargar resultado
            if os.path.exists(ruta_tif):
                raster_layer = QgsRasterLayer(ruta_tif, f"DEM-{nombre_sb}")
                if raster_layer.isValid():
                    QgsProject.instance().addMapLayer(raster_layer, False)
                    
                    # Buscar el grupo SB-X y añadir el ráster
                    grupo_sb = grupo_padre.findGroup(nombre_sb) if grupo_padre else None
                    if grupo_sb:
                        grupo_sb.addLayer(raster_layer)
                        print(f"✅ {nombre_raster_salida} procesado y organizado.")
                    else:
                        print(f"⚠️ Grupo {nombre_sb} no encontrado, ráster guardado pero no organizado.")
        else:
            print(f"⚠️ Archivo no encontrado, saltando: {ruta_shp}")

print("\n🚀 Proceso masivo completado.")
