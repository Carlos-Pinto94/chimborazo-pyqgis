# ESTILOS PARA SUB BASIN
# Extracted from PYTHON QGISS.docx for the Chimborazo PyQGIS workflow.
# Run inside the QGIS Python console or with a QGIS Python environment.

from qgis.core import (QgsProject, QgsRasterShader, QgsColorRampShader,
                       QgsSingleBandPseudoColorRenderer)
from PyQt5.QtGui import QPainter, QColor

# Colores EXACTOS cpt-city Topography/elevation
COLOR_STOPS = [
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

def aplicar_estilo(layer):
    provider = layer.dataProvider()
    stats    = provider.bandStatistics(1)
    min_val  = stats.minimumValue
    max_val  = stats.maximumValue
    rng      = max_val - min_val

    if rng == 0:
        print(f"  ⚠ Rango 0 en '{layer.name()}', omitida.")
        return False

    items = [
        QgsColorRampShader.ColorRampItem(
            min_val + t * rng,
            color,
            f"{min_val + t * rng:.0f} m"
        )
        for t, color in COLOR_STOPS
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
    layer.setBlendMode(QPainter.CompositionMode_Multiply)  # igual que el original
    layer.triggerRepaint()
    return True

# ── Aplicar SOLO a capas DEM-SB- (sin SOMBRAS) ───────────────────────
ok, omitidas = 0, 0

for layer in QgsProject.instance().mapLayers().values():
    nombre = layer.name()
    if nombre.startswith("DEM-SB-") and "SOMBRA" not in nombre.upper():
        if aplicar_estilo(layer):
            print(f"✅ {nombre} | {layer.dataProvider().bandStatistics(1).minimumValue:.0f} m – {layer.dataProvider().bandStatistics(1).maximumValue:.0f} m")
            ok += 1
        else:
            omitidas += 1

print(f"\n✓ Actualizadas: {ok} | Omitidas: {omitidas}")
