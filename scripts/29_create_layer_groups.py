# Creacion de Carpetas en Qguis
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

from qgis.core import QgsProject

# Obtener la raíz del árbol de capas
root = QgsProject.instance().layerTreeRoot()

# 1. Lista de los grupos principales que solicitaste
grupos_principales = ["PREPARACION", "DATOS CRUDOS", "DEM GENERADOS", "MAPAS", "SUBCUENCAS"]

# 2. Crear los grupos principales
for nombre in grupos_principales:
    # Verificamos si ya existe para no duplicar
    if not root.findGroup(nombre):
        grupo = root.addGroup(nombre)
        
        # 3. Si el grupo es "SUBCUENCAS", creamos dentro los 46 subgrupos
        if nombre == "SUBCUENCAS":
            for i in range(1, 47):
                grupo.addGroup(f"SB-{i}")
        
        print(f"✅ Grupo '{nombre}' creado correctamente.")
    else:
        print(f"ℹ El grupo '{nombre}' ya existe.")

print("\n🚀 Estructura de carpetas en el Panel de Capas finalizada.")
