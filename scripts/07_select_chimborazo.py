# SELECCIONA CHIMBORAZO
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

# Obtener la capa activa
layer = iface.activeLayer()

# Verificar que la capa sea la correcta (nxprovincias)
if layer.name() == 'nxprovincias':
    # Seleccionar usando el campo DPA_DESPRO (nombre de la provincia)
    # Ajusta 'CHIMBORAZO' si el nombre en tu tabla tiene tilde o mayúsculas distintas
    expression = "\"DPA_DESPRO\" = 'CHIMBORAZO'"
    layer.selectByExpression(expression, QgsVectorLayer.SetSelection)
    
    # Hacer zoom a la selección (opcional)
    iface.mapCanvas().zoomToSelected(layer)
else:
    print("Por favor, selecciona la capa 'nxprovincias' en el panel de capas.")
