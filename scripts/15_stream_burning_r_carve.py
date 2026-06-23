# DEM BURNED
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import processing
import os
from qgis.core import QgsProject, QgsRasterLayer

# ── Configuración ────────────────────────────────────────────────────
NOMBRE_DEM   = "DEM_Chimborazo"
NOMBRE_RIOS  = "RIOS_LIMPIOS"
CARPETA_SAL  = r"C:\Users\usuario\Desktop\Python Chimborazo\Raster Creados"
PROFUNDIDAD  = 0.5

os.makedirs(CARPETA_SAL, exist_ok=True)
ruta_output  = os.path.join(CARPETA_SAL, "DEM BURNED.tif")
ruta_points  = os.path.join(CARPETA_SAL, "stream_points.gpkg")  # ← salida obligatoria

def get_layer(nombre):
    capas = QgsProject.instance().mapLayersByName(nombre)
    if not capas:
        raise ValueError(f"Capa '{nombre}' no encontrada.")
    return capas[0]

try:
    layer_dem  = get_layer(NOMBRE_DEM)
    layer_rios = get_layer(NOMBRE_RIOS)

    print(f"DEM cargado:  {layer_dem.name()}  |  CRS: {layer_dem.crs().authid()}")
    print(f"Ríos cargado: {layer_rios.name()} |  CRS: {layer_rios.crs().authid()}")
    print("Ejecutando r.carve...")

    processing.run("grass:r.carve", {
        'raster':                       layer_dem,
        'vector':                       layer_rios,
        'width':                        0,           # ancho de celda automático
        'depth':                        PROFUNDIDAD, # 0.5 m (Sierra ecuatoriana)
        '-n':                           False,
        'output':                       ruta_output,
        'points':                       ruta_points, # ← esto faltaba
        'GRASS_REGION_PARAMETER':       layer_dem,   # extensión tomada del DEM
        'GRASS_REGION_CELLSIZE_PARAMETER': 0,
        'GRASS_RASTER_FORMAT_OPT':      '',
        'GRASS_RASTER_FORMAT_META':     '',
        'GRASS_SNAP_TOLERANCE_PARAMETER': -1,
        'GRASS_MIN_AREA_PARAMETER':     0.0001,
        'GRASS_OUTPUT_TYPE_PARAMETER':  0,
        'GRASS_VECTOR_DSCO':            '',
        'GRASS_VECTOR_LCO':             '',
        'GRASS_VECTOR_EXPORT_NOCAT':    False
    })

    if os.path.exists(ruta_output):
        capa_burned = QgsRasterLayer(ruta_output, "DEM BURNED")
        if capa_burned.isValid():
            QgsProject.instance().addMapLayer(capa_burned)
            print("✓ DEM BURNED generado y cargado en QGIS.")
            print(f"  Ruta: {ruta_output}")
            print("  Si el flujo no sigue los ríos → cambia PROFUNDIDAD a 1 o 2 y repite.")
        else:
            print("⚠ Archivo creado pero capa no válida en QGIS.")
    else:
        print("✗ No se generó el archivo.")

except ValueError as ve:
    print(f"Error de capa: {ve}")
except Exception as e:
    print(f"Error inesperado: {e}")
    import traceback
    traceback.print_exc()
