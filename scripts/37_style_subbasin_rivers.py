# ESTILOS RIOS SUB BASIN
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

from qgis.core import QgsProject, QgsSingleSymbolRenderer, QgsLineSymbol
from PyQt5.QtGui import QColor

color_celeste = QColor("#00BFFF")
grosor        = 0.6
ok            = 0

for layer in QgsProject.instance().mapLayers().values():
    # Filtro en mayúsculas para capturar "RIOS-SB-1", "Rios SB-1", etc.
    if "RIOS" in layer.name().upper():
        symbol   = QgsLineSymbol.createSimple({'color': color_celeste.name(), 'width': str(grosor)})
        renderer = QgsSingleSymbolRenderer(symbol)
        layer.setRenderer(renderer)
        layer.triggerRepaint()
        print(f"✅ Estilo aplicado: {layer.name()}")
        ok += 1

if ok == 0:
    print("❌ No se encontró ninguna capa con 'RIOS' en el nombre. Capas disponibles:")
    for layer in QgsProject.instance().mapLayers().values():
        print(f"   → '{layer.name()}'")
else:
    print(f"\n🚀 Estilo aplicado a {ok} capas.")
