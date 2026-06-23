# RAMPA DE COLOR
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

from qgis.core import (QgsProject, QgsRasterShader, QgsColorRampShader,
                       QgsSingleBandPseudoColorRenderer)
from PyQt5.QtGui import QPainter, QColor

layer_name = "DEM-TRADUCIDO-RELLENADO"
layers = QgsProject.instance().mapLayersByName(layer_name)

if layers:
    layer = layers[0]
    provider = layer.dataProvider()

    stats = provider.bandStatistics(1)
    min_val = stats.minimumValue  # -57
    max_val = stats.maximumValue  # 6261
    rng = max_val - min_val

    # Colores EXACTOS de cpt-city Topography/elevation
    color_stops = [
        (0.000, QColor("#336600")),
        (0.055, QColor("#499A00")),
        (0.110, QColor("#70B015")),
        (0.170, QColor("#A0C83A")),
        (0.230, QColor("#C8DD78")),
        (0.290, QColor("#E8EDA0")),
        (0.350, QColor("#F5E690")),
        (0.420, QColor("#F0C050")),
        (0.500, QColor("#E8A020")),
        (0.580, QColor("#D07010")),
        (0.660, QColor("#B05010")),
        (0.740, QColor("#8B3A0F")),
        (0.820, QColor("#6B2A08")),
        (0.880, QColor("#C8A882")),
        (0.930, QColor("#DDC8B0")),
        (0.970, QColor("#EDE0D0")),
        (1.000, QColor("#FFFFFF")),
    ]

    items = [
        QgsColorRampShader.ColorRampItem(
            min_val + t * rng,
            color,
            f"{min_val + t * rng:.0f} m"
        )
        for t, color in color_stops
    ]

    shader = QgsColorRampShader()
    shader.setColorRampType(QgsColorRampShader.Interpolated)
    shader.setColorRampItemList(items)

    raster_shader = QgsRasterShader()
    raster_shader.setMinimumValue(min_val)
    raster_shader.setMaximumValue(max_val)
    raster_shader.setRasterShaderFunction(shader)

    renderer = QgsSingleBandPseudoColorRenderer(provider, 1, raster_shader)
    renderer.setClassificationMin(min_val)
    renderer.setClassificationMax(max_val)

    layer.setRenderer(renderer)
    layer.setBlendMode(QPainter.CompositionMode_Multiply)
    layer.triggerRepaint()

    print(f"✓ Rampa elevation aplicada | {min_val:.0f} m – {max_val:.0f} m")

else:
    print(f"Error: No se encontró '{layer_name}'.")
