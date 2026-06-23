# ESTILOS DE RIOS UNIDOS
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

from qgis.core import (QgsProject, QgsSymbol, QgsSingleSymbolRenderer, 
                       QgsFillSymbol, QgsLineSymbol)
from PyQt5.QtGui import QColor

# 1. Identificar la capa
capa_name = "RIOS_UNIDOS"
capas = QgsProject.instance().mapLayersByName(capa_name)

if capas:
    layer = capas[0]
    
    # 2. Crear un símbolo de línea
    # El manual pide un color alusivo a ríos (celeste/azul) y anchura 0.6
    symbol = QgsLineSymbol.createSimple({
        'color': '100,150,255', # Un tono azul/celeste agradable
        'width': '0.6',
        'capstyle': 'round',
        'joinstyle': 'round'
    })
    
    # 3. Aplicar el renderizador de símbolo único a la capa
    renderer = QgsSingleSymbolRenderer(symbol)
    layer.setRenderer(renderer)
    
    # 4. Actualizar la interfaz
    layer.triggerRepaint()
    iface.layerTreeView().refreshLayerSymbology(layer.id())
    
    print(f"Simbología aplicada correctamente a {capa_name}.")
else:
    print(f"Error: No se encontró la capa '{capa_name}'.")
