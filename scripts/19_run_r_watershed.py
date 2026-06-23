# r.watershed
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

from qgis.core import QgsProject
import processing
import os

def ejecutar_r_watershed_directo():
    # 1. Buscar la capa directamente por su nombre
    nombre_capa = "DEM FILLED"
    capas = QgsProject.instance().mapLayersByName(nombre_capa)
    
    if not capas:
        print(f"❌ ERROR: No se encontró ninguna capa llamada '{nombre_capa}' en el proyecto.")
        return
    
    dem_layer = capas[0]
    print(f"🚀 Iniciando análisis hidrológico con la capa: {dem_layer.name()}")
    
    # 2. Configurar rutas en 'Raster Creados'
    carpeta_salida = r"C:\Users\usuario\Desktop\Python Chimborazo\Raster Creados"
    if not os.path.exists(carpeta_salida):
        os.makedirs(carpeta_salida)

    # 3. Parámetros exactos del manual (D8, 3333, 300)
    parametros = {
        'elevation': dem_layer,
        'threshold': 3333,
        'memory': 300,
        'flags': 'D', 
        'accumulation': os.path.join(carpeta_salida, "FLOW_ACUMULATION.tif"),
        'drainage': os.path.join(carpeta_salida, "FLOW_DIRECTION.tif"),
        'basin': os.path.join(carpeta_salida, "SUB_BASSIN.tif"),
        'stream': os.path.join(carpeta_salida, "STREAM_SEGMENTS.tif")
    }

    print("⏳ Ejecutando r.watershed (GRASS)...")
    
    try:
        processing.run("grass7:r.watershed", parametros)
        
        # 4. Cargar resultados y darles nombre
        nombres = ["FLOW_ACUMULATION", "FLOW_DIRECTION", "SUB_BASSIN", "STREAM_SEGMENTS"]
        for nombre in nombres:
            ruta = os.path.join(carpeta_salida, f"{nombre}.tif")
            if os.path.exists(ruta):
                # Usamos QgsRasterLayer para añadirla con el nombre exacto
                from qgis.core import QgsRasterLayer
                capa = QgsRasterLayer(ruta, nombre)
                QgsProject.instance().addMapLayer(capa)
        
        print("🎯 ¡Análisis finalizado! Capas cargadas con sus nombres correctos.")

    except Exception as e:
        print(f"❌ Falló el procesamiento: {e}")

# Ejecutar la función
ejecutar_r_watershed_directo()
