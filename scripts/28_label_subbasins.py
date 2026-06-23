# Cuenca etiquetas sub bbasin
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

from qgis.core import (QgsProject, QgsField, QgsFeature, QgsVectorLayer)
from PyQt5.QtCore import QVariant

# ── Configuración ─
NOMBRE_CAPA = "CUENCA_SHAPE_VALIDO"   # cambia si tu capa tiene otro nombre exacto

def get_layer(nombre):
    capas = QgsProject.instance().mapLayersByName(nombre)
    if not capas:
        print(f"❌ Capa '{nombre}' no encontrada. Capas disponibles:")
        for c in QgsProject.instance().mapLayers().values():
            print(f"   → '{c.name()}'")
        return None
    return capas[0]

layer = get_layer(NOMBRE_CAPA)

if layer:
    layer.startEditing()

    # ── Agregar campo "Sub_Basin" si no existe ───────────────────────
    if "Sub_Basin" not in [f.name() for f in layer.fields()]:
        layer.addAttribute(QgsField("Sub_Basin", QVariant.String))
        layer.updateFields()
        print("✓ Campo 'Sub_Basin' creado.")
    else:
        print("ℹ Campo 'Sub_Basin' ya existe, se sobreescribirán los valores.")

    # ── Asignar nombre a cada feature ──────────────────────
    idx = layer.fields().indexOf("Sub_Basin")
    
    for i, feature in enumerate(layer.getFeatures(), start=1):
        layer.changeAttributeValue(feature.id(), idx, f"Sub Basin {i}")

    # ── Guardar edición ───────────────────────────
    layer.commitChanges()
    layer.triggerRepaint()

    total = layer.featureCount()
    print(f"✓ {total} subcuencas etiquetadas: Sub Basin 1 → Sub Basin {total}")
