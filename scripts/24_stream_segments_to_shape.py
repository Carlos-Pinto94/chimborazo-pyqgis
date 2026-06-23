# TRANSFORMACIÓN DE DEM STREAM SEGMENTS A SHAPE
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import processing
import os
from qgis.core import QgsProject, QgsVectorLayer

# ── Configuración ────────────────────────────────────────────────────
CARPETA_BASE   = r"C:\Users\usuario\Desktop\Python Chimborazo"
CARPETA_SHAPES = os.path.join(CARPETA_BASE, "Shape Creados")
RUTA_INPUT     = os.path.join(CARPETA_BASE, "Raster Creados", "STREAM_SEGMENTS.tif")
RUTA_OUTPUT    = os.path.join(CARPETA_SHAPES, "RIOS SHAPES.shp")  # nombre como en tu manual

os.makedirs(CARPETA_SHAPES, exist_ok=True)

try:
    if not os.path.exists(RUTA_INPUT):
        raise FileNotFoundError(f"No se encuentra: {RUTA_INPUT}")

    print("Convirtiendo STREAM_SEGMENTS a líneas vectoriales...")

    processing.run("grass:r.to.vect", {
        'input':   RUTA_INPUT,
        'type':    0,           # 0 = line (el parámetro correcto en GRASS GIS)
        'column':  'value',
        '-s':      False,       # no smooth corners
        '-v':      False,       # no use raster values as categories
        '-z':      False,       # no write z coordinate
        '-b':      False,       # no build topology
        '-t':      False,       # no create table
        'output':  RUTA_OUTPUT,
        'GRASS_REGION_PARAMETER':          RUTA_INPUT,
        'GRASS_REGION_CELLSIZE_PARAMETER': 0,
        'GRASS_OUTPUT_TYPE_PARAMETER':     2,   # 2 = line
        'GRASS_VECTOR_DSCO':               '',
        'GRASS_VECTOR_LCO':                '',
        'GRASS_VECTOR_EXPORT_NOCAT':       False
    })

    if os.path.exists(RUTA_OUTPUT):
        capa = QgsVectorLayer(RUTA_OUTPUT, "RIOS SHAPES", "ogr")
        if capa.isValid():
            QgsProject.instance().addMapLayer(capa)
            print("✓ RIOS SHAPES generado como líneas y cargado en QGIS.")
            print(f"  Ruta: {RUTA_OUTPUT}")
        else:
            print("⚠ Archivo creado pero capa no válida.")
    else:
        print("✗ No se generó el archivo. Ejecuta algorithmHelp para verificar parámetros.")

except FileNotFoundError as fe:
    print(f"Error de ruta: {fe}")
except Exception as e:
    print(f"Error inesperado: {e}")
    import traceback
    traceback.print_exc()
