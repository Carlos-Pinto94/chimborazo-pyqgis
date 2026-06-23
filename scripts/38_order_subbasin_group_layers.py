# ORDEN JERARQUICO
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

from qgis.core import QgsProject

root = QgsProject.instance().layerTreeRoot()
grupo_principal = root.findGroup("SUBCUENCAS")

if grupo_principal:
    # 1. Definimos el orden de prioridad (prefijos que identifican a las capas)
    orden_prioridad = ["RIOS-SB-", "DEM-SB-", "SOMBRA", "SB-"]
    
    # 2. Recorremos cada subgrupo
    for grupo_sb in grupo_principal.children():
        # Obtenemos las capas actuales y las separamos por su nombre
        nodos = grupo_sb.children()
        
        # Diccionario para clasificar nodos según el orden
        clasificados = {p: None for p in orden_prioridad}
        
        for nodo in nodos:
            for p in orden_prioridad:
                if p in nodo.name():
                    clasificados[p] = nodo
                    break
        
        # 3. Reinsertar en el orden correcto (de abajo hacia arriba para que el primero quede arriba)
        # Invertimos la lista de prioridad para insertar primero lo que va al final
        for p in reversed(orden_prioridad):
            nodo = clasificados[p]
            if nodo:
                # Movemos el nodo al principio (índice 0)
                grupo_sb.insertChildNode(0, nodo.clone())
                grupo_sb.removeChildNode(nodo)
    
    print("✅ Orden jerárquico aplicado correctamente sin errores.")
else:
    print("❌ No se encontró el grupo 'SUBCUENCAS'.")
