# LONGITUD AXIAL
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import os
from qgis.core import QgsProject, QgsField, QgsVectorLayer
from PyQt5.QtCore import QVariant
import processing

RUTA_SHAPES = r"C:\Users\usuario\Desktop\Python Chimborazo\Shape Creados"

root            = QgsProject.instance().layerTreeRoot()
grupo_principal = root.findGroup("SUBCUENCAS")
ok, omitidos    = 0, 0

for i in range(1, 47):
    nombre_sb   = f"SB-{i}"
    nombre_rios = f"RIOS-SB-{i}"

    capas_sb   = QgsProject.instance().mapLayersByName(nombre_sb)
    capas_rios = QgsProject.instance().mapLayersByName(nombre_rios)

    if not capas_sb:
        print(f"⚠ No encontrada: {nombre_sb}")
        omitidos += 1
        continue

    capa_sb = capas_sb[0]

    # ── PASO 1: Agregar campo Lc (Km) si no existe ───────────────────
    capa_sb.startEditing()
    if "Lc (Km)" not in [f.name() for f in capa_sb.fields()]:
        capa_sb.addAttribute(QgsField("Lc (Km)", QVariant.Double, 'double', 10, 4))
        capa_sb.updateFields()
        print(f"✓ Campo 'Lc (Km)' creado en {nombre_sb}")

    idx_lc = capa_sb.fields().indexOf("Lc (Km)")

    # ── PASO 2: Calcular longitud axial desde RIOS-SB-i ─────────────
    lc_km = None

    if capas_rios:
        capa_rios = capas_rios[0]

        # Longitud total de todos los segmentos de río en la subcuenca
        longitud_total_m = 0.0
        for feat in capa_rios.getFeatures():
            geom = feat.geometry()
            if geom:
                longitud_total_m += geom.length()

        # Convertir a km
        lc_km = longitud_total_m / 1000.0
        print(f"  {nombre_sb} → Lc = {lc_km:.4f} km (desde {nombre_rios})")
    else:
        # Si no hay capa de ríos, calcular desde el eje mayor del bbox de la subcuenca
        for feat in capa_sb.getFeatures():
            geom = feat.geometry()
            if geom:
                bbox  = geom.boundingBox()
                ancho = bbox.width()
                alto  = bbox.height()
                lc_km = max(ancho, alto) / 1000.0
        print(f"  ⚠ {nombre_rios} no encontrada → Lc estimada desde bbox: {lc_km:.4f} km")

    # ── PASO 3: Escribir valor en la tabla de atributos ──────────────
    if lc_km is not None:
        for feat in capa_sb.getFeatures():
            capa_sb.changeAttributeValue(feat.id(), idx_lc, round(lc_km, 4))

    capa_sb.commitChanges()
    capa_sb.triggerRepaint()
    ok += 1

print(f"\n✓ Procesadas: {ok} | Omitidas: {omitidos}")
