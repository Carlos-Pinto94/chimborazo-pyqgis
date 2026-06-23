# APAGO SHAPE DE SUB BASIN
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

from qgis.core import QgsProject

root = QgsProject.instance().layerTreeRoot()
grupo_principal = root.findGroup("SUBCUENCAS")

if grupo_principal:
    # Recorrer cada subgrupo SB-1, SB-2...
    for subgrupo in grupo_principal.children():
        for capa_node in subgrupo.children():
            # Obtener el objeto capa real
            capa = capa_node.layer()
            
            if capa:
                # Si es tipo Vector (Shapefile), apagar
                if capa.type() == capa.VectorLayer:
                    capa_node.setItemVisibilityChecked(False)
                # Si es tipo Raster (DEM o SOMBRA), encender
                elif capa.type() == capa.RasterLayer:
                    capa_node.setItemVisibilityChecked(True)
                    
    print("✅ Configuración aplicada: Shapes apagados, Rásteres encendidos.")
else:
    print("❌ No se encontró el grupo 'SUBCUENCAS'.")
