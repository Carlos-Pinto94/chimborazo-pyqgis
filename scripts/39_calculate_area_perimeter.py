# AREA Y PERIMETRO
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

from qgis.core import QgsProject, QgsField, QgsExpression, QgsExpressionContext, QgsExpressionContextUtils
from PyQt5.QtCore import QVariant

# --- CONFIGURACIÓN ---
# Asegúrate de que las capas estén cargadas en el panel con el nombre "SB-1", "SB-2", etc.
for i in range(1, 47):
    nombre_capa = f"SB-{i}"
    capa = QgsProject.instance().mapLayersByName(nombre_capa)
    
    if capa:
        vector_layer = capa[0]
        # Iniciar edición
        vector_layer.startEditing()
        
        # 1. Crear campos si no existen
        provider = vector_layer.dataProvider()
        fields_to_add = [
            QgsField("AREA_KM2", QVariant.Double, len=10, prec=3),
            QgsField("PERIMER_KM", QVariant.Double, len=10, prec=3)
        ]
        provider.addAttributes(fields_to_add)
        vector_layer.updateFields()
        
        # 2. Calcular valores
        # Área: $area / 1000000
        expr_area = QgsExpression("$area / 1000000")
        # Perímetro: $perimeter / 1000
        expr_perim = QgsExpression("$perimeter / 1000")
        
        context = QgsExpressionContext()
        context.appendScopes(QgsExpressionContextUtils.globalProjectLayerScopes(vector_layer))
        
        idx_area = vector_layer.fields().lookupField("AREA_KM2")
        idx_perim = vector_layer.fields().lookupField("PERIMER_KM")
        
        for feature in vector_layer.getFeatures():
            context.setFeature(feature)
            vector_layer.changeAttributeValue(feature.id(), idx_area, expr_area.evaluate(context))
            vector_layer.changeAttributeValue(feature.id(), idx_perim, expr_perim.evaluate(context))
        
        # Guardar cambios
        vector_layer.commitChanges()
        print(f"✅ Calculado: {nombre_capa}")
    else:
        print(f"⚠️ No se encontró la capa: {nombre_capa}")

print("\n🚀 Proceso masivo de cálculo de geometría finalizado.")
