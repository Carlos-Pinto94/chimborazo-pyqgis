# DEM CALCULO PENDIENTES
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import os
import processing
from qgis.core import QgsProject, QgsRasterLayer

# --- CONFIGURACIÓN ---
RUTA_RASTERS = r"C:\Users\usuario\Desktop\Python Chimborazo\Raster Creados"

root            = QgsProject.instance().layerTreeRoot()
grupo_principal = root.findGroup("SUBCUENCAS")
ok, omitidos    = 0, 0

for i in range(1, 47):
    nombre_dem    = f"DEM-SB-{i}"
    nombre_salida = f"PENDIENTE-SB-{i}.tif"
    ruta_salida   = os.path.join(RUTA_RASTERS, nombre_salida)

    capas_dem = QgsProject.instance().mapLayersByName(nombre_dem)

    if not capas_dem:
        print(f"⚠ No encontrada: {nombre_dem}")
        omitidos += 1
        continue

    print(f"⚙ Calculando pendiente: {nombre_dem}...")

    processing.run("gdal:slope", {
        'INPUT':      capas_dem[0],
        'BAND':       1,
        'SCALE':      1.0,
        'AS_PERCENT': False,   # False=grados, True=porcentaje
        'COMPUTE_EDGES': False,
        'ZEVENBERGEN': False,
        'OUTPUT':     ruta_salida
    })

    if os.path.exists(ruta_salida):
        capa = QgsRasterLayer(ruta_salida, f"PENDIENTE-SB-{i}")
        if capa.isValid():
            QgsProject.instance().addMapLayer(capa, False)
            grupo_sb = grupo_principal.findGroup(f"SB-{i}") if grupo_principal else None
            if grupo_sb:
                grupo_sb.addLayer(capa)
            print(f"✅ PENDIENTE-SB-{i} generada y cargada.")
            ok += 1
        else:
            print(f"⚠ Archivo creado pero capa no válida: {nombre_salida}")
    else:
        print(f"✗ No se generó: {nombre_salida}")
        omitidos += 1

print(f"\n✓ Generadas: {ok} | Omitidas: {omitidos}")
