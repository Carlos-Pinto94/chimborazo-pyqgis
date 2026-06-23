# SIMBOLOGIA 8 DIRECCIONES FLOW DIRECTION
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import os
from qgis.core import (QgsProject, QgsRasterLayer, QgsPalettedRasterRenderer,
                        QgsColorRampShader, QgsRandomColorRamp)
from qgis.PyQt.QtGui import QColor

# ── Configuración ────────────────────────────────────────────────────
NOMBRE_FLOWDIR = "ABS_FLOW_DIRECTION"   # nombre exacto en tu panel de capas

# Etiquetas D8: valor → dirección
D8_LABELS = {
    1: ("NORESTE",  "#FF0000"),   # rojo
    2: ("NORTE",    "#FF8C00"),   # naranja
    3: ("NOROESTE", "#FFFF00"),   # amarillo
    4: ("OESTE",    "#00FF00"),   # verde
    5: ("SUROESTE", "#00FFFF"),   # cian
    6: ("SUR",      "#0000FF"),   # azul
    7: ("SURESTE",  "#8B00FF"),   # violeta
    8: ("ESTE",     "#FF00FF"),   # magenta
}

def get_layer(nombre):
    capas = QgsProject.instance().mapLayersByName(nombre)
    if not capas:
        raise ValueError(f"Capa '{nombre}' no encontrada.")
    return capas[0]

try:
    layer = get_layer(NOMBRE_FLOWDIR)
    print(f"Capa cargada: {layer.name()}")

    # Construir clases de paleta (Valores en paleta/únicos)
    clases = []
    for valor, (etiqueta, color_hex) in D8_LABELS.items():
        clase = QgsPalettedRasterRenderer.Class(
            valor,
            QColor(color_hex),
            etiqueta
        )
        clases.append(clase)

    # Aplicar renderer tipo "Paleted" (equivale a Valores en paleta/únicos)
    renderer = QgsPalettedRasterRenderer(
        layer.dataProvider(),
        1,          # banda 1
        clases
    )
    layer.setRenderer(renderer)
    layer.triggerRepaint()

    print("✓ Simbología D8 aplicada correctamente:")
    for v, (lbl, col) in D8_LABELS.items():
        print(f"   {v} → {lbl}  ({col})")
    print("La capa ABS FLOW DIRECTION está lista como entrada para r.water.outlet.")

except ValueError as ve:
    print(f"Error de capa: {ve}")
except Exception as e:
    print(f"Error inesperado: {e}")
    import traceback
    traceback.print_exc()
