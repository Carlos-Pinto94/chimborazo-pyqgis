# DEM FILLED
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import processing
import os
from qgis.core import QgsProject, QgsRasterLayer

# ── Configuración ────────────────────────────────────────────────────
NOMBRE_DEM_BURNED = "DEM BURNED"
CARPETA_SAL       = r"C:\Users\usuario\Desktop\Python Chimborazo\Raster Creados"

os.makedirs(CARPETA_SAL, exist_ok=True)
ruta_filled    = os.path.join(CARPETA_SAL, "DEM FILLED.tif")
ruta_flowdir   = os.path.join(CARPETA_SAL, "tmp_flowdir.tif")   # temporal
ruta_problems  = os.path.join(CARPETA_SAL, "tmp_problems.tif")  # temporal

def get_layer(nombre):
    capas = QgsProject.instance().mapLayersByName(nombre)
    if not capas:
        raise ValueError(f"Capa '{nombre}' no encontrada.")
    return capas[0]

try:
    layer_burned = get_layer(NOMBRE_DEM_BURNED)

    print(f"DEM BURNED cargado: {layer_burned.name()} | CRS: {layer_burned.crs().authid()}")
    print("Ejecutando r.fill.dir...")

    processing.run("grass:r.fill.dir", {
        'input':                        layer_burned,   # paso 2: Elevación = DEM BURNED
        'output':                       ruta_filled,    # paso 3: Depressionless DEM → DEM FILLED
        'direction':                    ruta_flowdir,   # paso 4: Flow direction → temporal
        'areas':                        ruta_problems,  # paso 4: Problem areas → temporal
        'format':                       0,              # formato GRASS por defecto
        'GRASS_REGION_PARAMETER':       layer_burned,   # extensión tomada del DEM BURNED
        'GRASS_REGION_CELLSIZE_PARAMETER': 0,
        'GRASS_RASTER_FORMAT_OPT':      '',
        'GRASS_RASTER_FORMAT_META':     ''
    })

    if os.path.exists(ruta_filled):
        capa_filled = QgsRasterLayer(ruta_filled, "DEM FILLED")
        if capa_filled.isValid():
            QgsProject.instance().addMapLayer(capa_filled)
            print("✓ DEM FILLED generado y cargado en QGIS.")
            print(f"  Ruta: {ruta_filled}")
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
