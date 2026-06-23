# RECORTE DE RIOS DENTRO DE CADA SUB BASIN
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import os
import processing
from qgis.core import QgsProject, QgsVectorLayer

# --- CONFIGURACIÓN ---
nombre_capa_rios = "RIOS SHAPES"
ruta_shapes_sb   = r"C:\Users\usuario\Desktop\Python Chimborazo\Shape Creados"
ruta_destino     = r"C:\Users\usuario\Desktop\Python Chimborazo\Shape Creados"  # ← misma carpeta

os.makedirs(ruta_destino, exist_ok=True)

layers = QgsProject.instance().mapLayersByName(nombre_capa_rios)
if not layers:
    print(f"❌ No se encuentra la capa '{nombre_capa_rios}'.")
else:
    capa_rios       = layers[0]
    root            = QgsProject.instance().layerTreeRoot()
    grupo_principal = root.findGroup("SUBCUENCAS")

    for i in range(1, 47):
        nombre_sb      = f"SB-{i}"
        ruta_shp_sb    = os.path.join(ruta_shapes_sb, f"{nombre_sb}.shp")
        ruta_rio_salida = os.path.join(ruta_destino, f"RIOS-{nombre_sb}.shp")  # ← RIOS-SB-1.shp

        if not os.path.exists(ruta_shp_sb):
            continue

        processing.run("native:clip", {
            'INPUT':   capa_rios,
            'OVERLAY': ruta_shp_sb,
            'OUTPUT':  ruta_rio_salida
        })

        if os.path.exists(ruta_rio_salida):
            layer_rio = QgsVectorLayer(ruta_rio_salida, f"RIOS-{nombre_sb}", "ogr")
            if layer_rio.isValid():
                QgsProject.instance().addMapLayer(layer_rio, False)
                grupo_sb = grupo_principal.findGroup(nombre_sb) if grupo_principal else None
                if grupo_sb:
                    grupo_sb.addLayer(layer_rio)
                print(f"✅ RIOS-{nombre_sb} guardado en Shape Creados")

print("\n🚀 Recorte vectorial de ríos finalizado.")
