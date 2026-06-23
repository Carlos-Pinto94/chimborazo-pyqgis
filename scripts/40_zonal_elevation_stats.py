# GENERACION DE COTAS
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import os
import processing
from qgis.core import QgsProject, QgsVectorLayer

RUTA_SHAPES = r"C:\Users\usuario\Desktop\Python Chimborazo\Shape Creados"
STATS       = [2, 5, 6]  # 2=Media, 5=Mínimo, 6=Máximo

root            = QgsProject.instance().layerTreeRoot()
grupo_principal = root.findGroup("SUBCUENCAS")
ok, omitidos    = 0, 0

for i in range(1, 47):
    nombre_sb  = f"SB-{i}"
    nombre_dem = f"DEM-SB-{i}"

    capas_sb  = QgsProject.instance().mapLayersByName(nombre_sb)
    capas_dem = QgsProject.instance().mapLayersByName(nombre_dem)

    if not capas_sb or not capas_dem:
        print(f"⚠ No encontradas: {nombre_sb}")
        omitidos += 1
        continue

    ruta_salida = os.path.join(RUTA_SHAPES, f"COTAS-{nombre_sb}.shp")

    print(f"⚙ Procesando {nombre_sb}...")

    processing.run("native:zonalstatisticsfb", {
        'INPUT':         capas_sb[0],
        'INPUT_RASTER':  capas_dem[0],
        'RASTER_BAND':   1,
        'COLUMN_PREFIX': 'Cot_',
        'STATISTICS':    STATS,
        'OUTPUT':        ruta_salida
    })

    if os.path.exists(ruta_salida):
        capa = QgsVectorLayer(ruta_salida, f"COTAS-{nombre_sb}", "ogr")
        if capa.isValid():
            QgsProject.instance().addMapLayer(capa, False)
            grupo_sb = grupo_principal.findGroup(nombre_sb) if grupo_principal else None
            if grupo_sb:
                grupo_sb.addLayer(capa)
            campos = [f.name() for f in capa.fields()]
            print(f"✅ {nombre_sb}: {campos}")
            ok += 1
    else:
        omitidos += 1

print(f"\n✓ Generadas: {ok} | Omitidas: {omitidos}")
