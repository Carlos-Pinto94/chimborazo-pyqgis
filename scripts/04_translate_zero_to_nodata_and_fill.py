# DEM TRADUCIDO
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

import os
from osgeo import gdal

# 1. Definir rutas
folder = "C:/Users/usuario/Desktop/Python Chimborazo/Raster Creados"
input_path = os.path.join(folder, "DEM-REPROYECTADO-UNIDO.tif")
output_path = os.path.join(folder, "DEM-TRADUCIDO.tif")

# 2. Asegurarse de que el archivo no esté bloqueado (si existe, intentamos borrarlo antes)
if os.path.exists(output_path):
    try:
        os.remove(output_path)
    except:
        print("El archivo está abierto en QGIS. Por favor, elimínalo del panel de Capas primero.")

# 3. Ejecutar la traducción directamente con GDAL
# Esto crea el nuevo archivo definiendo que el valor 0 sea NoData
ds = gdal.Open(input_path)
ds_out = gdal.Translate(output_path, ds, creationOptions=['COMPRESS=DEFLATE'], noData=0)

# Cerrar los archivos para liberar memoria y asegurar que se escriban en disco
ds = None
ds_out = None

# 4. Cargar en QGIS
if os.path.exists(output_path):
    iface.addRasterLayer(output_path, "DEM-TRADUCIDO")
    print("¡Éxito! Archivo creado y cargado correctamente.")
else:
    print("Error: No se pudo crear el archivo. Revisa si tienes permisos de escritura en la carpeta.")

# DESPUES DE TENER los ceros tratados como valores nulos) RELLENAR OTRA VEZ
import processing
import os

# 1. Definir rutas
# Usamos el archivo que ya tiene los NoData definidos (DEM-TRADUCIDO.tif)
base_path = "C:/Users/usuario/Desktop/Python Chimborazo/Raster Creados"
input_path = os.path.join(base_path, "DEM-TRADUCIDO.tif")
output_path = os.path.join(base_path, "DEM-TRADUCIDO-RELLENADO.tif")

# 2. Verificar que el archivo base existe
if os.path.exists(input_path):
    print("Iniciando relleno de huecos (Fill NoData)...")
    
    # 3. Ejecutar la herramienta de relleno de GDAL
    # Equivalente al paso 7 de tu manual:
    # Distancia máxima: 300, Iteraciones: 3
    processing.run("gdal:fillnodata", {
        'INPUT': input_path,
        'BAND': 1,
        'DISTANCE': 300,
        'ITERATIONS': 3,
        'OUTPUT': output_path
    })
    
    # 4. Cargar el resultado en QGIS
    iface.addRasterLayer(output_path, "DEM-TRADUCIDO-RELLENADO")
    print(f"¡Éxito! Archivo generado: {output_path}")
else:
    print(f"Error: No se encuentra el archivo base en: {input_path}")
