# Chimborazo PyQGIS Workflow

This repository contains PyQGIS scripts for the automated watershed delineation and morphometric characterization workflow applied to Chimborazo, Ecuador.

The scripts were prepared for the paper submitted to TICEC 2026: **Automated Watershed Delineation and Morphometric Analysis in QGIS: A PyQGIS Workflow for Chimborazo, Ecuador**.

## Purpose

The workflow automates the processing chain from Digital Elevation Model (DEM) preparation to subbasin delineation and morphometric attribution using QGIS, GDAL, GRASS GIS and OpenStreetMap hydrography.

## Main stages

1. Project georeferencing and base map loading.
2. DEM reprojection, mosaicking and two-pass void filling.
3. Clipping to Chimborazo province.
4. Hydrography preparation from OpenStreetMap.
5. Stream burning with GRASS `r.carve`.
6. Depression removal with GRASS `r.fill.dir`.
7. Hydrological routing and subbasin delineation with GRASS `r.watershed` and `r.water.outlet`.
8. Conversion of raster outputs to vector layers.
9. Per-subbasin DEM, hillshade, river clipping and morphometric calculations.

## Coordinate reference system

EPSG:32717 — WGS 84 / UTM zone 17S.

## Data sources

- DEM: USGS EarthExplorer, SRTM 1 Arc-Second Global, nominal 30 m resolution.
- Hydrography: OpenStreetMap `waterway=river` and `waterway=stream`, retrieved with QuickOSM.
- Administrative boundary: Ecuadorian political-administrative shapefile.

## Software requirements

- QGIS with Processing toolbox enabled.
- GRASS GIS provider for QGIS.
- GDAL provider for QGIS.
- QuickOSM plugin, when downloading OpenStreetMap hydrography.

## How to use

Open QGIS, load the required DEM tiles, boundary layer and OSM hydrography layers, then run the scripts from the QGIS Python console following the numerical order in the `scripts/` folder.

Before running, update the local paths such as:

```python
C:/Users/usuario/Desktop/Python Chimborazo/
```

with the path used on your own computer.

## Scripts

- `scripts/01_set_crs_google_hybrid.py` — GEOREFERENCIACIÓN Y GOOGLE HYBRID
- `scripts/02_reproject_and_merge_dem.py` — REPROYECTAR Y UNIR
- `scripts/03_fill_nodata_first_pass.py` — FILL NO DATA
- `scripts/04_translate_zero_to_nodata_and_fill.py` — DEM TRADUCIDO
- `scripts/05_apply_elevation_color_ramp.py` — RAMPA DE COLOR
- `scripts/06_create_hillshade_dem.py` — MAPA DE SOMBRAS
- `scripts/07_select_chimborazo.py` — SELECCIONA CHIMBORAZO
- `scripts/08_export_chimborazo_boundary.py` — GUARDA SOLO CHIMBORAZO
- `scripts/09_clip_dem_to_chimborazo.py` — CORTA EL DEM RELLENADO A CHIMBORAZO
- `scripts/10_hillshade_chimborazo.py` — MAPA DE SOMBRAS A CHIMBORAZO
- `scripts/11_merge_waterway_river_stream.py` — UNE WATERWAY RIVER Y STREAM
- `scripts/12_style_merged_rivers.py` — ESTILOS DE RIOS UNIDOS
- `scripts/13_add_osm_basemap.py` — OPENSTREETMAP desde QuickMapServices
- `scripts/14_clip_rivers_to_chimborazo.py` — RIOS LIMPIOS
- `scripts/15_stream_burning_r_carve.py` — DEM BURNED
- `scripts/16_hillshade_burned_dem.py` — SOMBRA DEM BURNED
- `scripts/17_fill_depressions_r_fill_dir.py` — DEM FILLED
- `scripts/18_hillshade_filled_dem.py` — DEM FILLED SOMBRA
- `scripts/19_run_r_watershed.py` — r.watershed
- `scripts/20_abs_flow_direction.py` — ABS-FLOW-DIRECTION
- `scripts/21_style_d8_flow_direction.py` — SIMBOLOGIA 8 DIRECCIONES FLOW DIRECTION
- `scripts/22_create_outlet_watershed.py` — CREACION DE SUB CUENCAS
- `scripts/23_cuenca_to_shape.py` — CUENCA A SHAPE
- `scripts/24_stream_segments_to_shape.py` — TRANSFORMACIÓN DE DEM STREAM SEGMENTS A SHAPE
- `scripts/25_style_rivers_shapes.py` — ESTILOS RIOS SHAPES
- `scripts/26_clip_subbasin_raster_to_watershed.py` — CORTAR DEM SUB_BASSIN
- `scripts/27_subbasin_raster_to_shape.py` — DEM SUB BASSIN CORTADO A SHAPE
- `scripts/28_label_subbasins.py` — Cuenca etiquetas sub bbasin
- `scripts/29_create_layer_groups.py` — Creacion de Carpetas en Qguis
- `scripts/30_export_each_subbasin_shape.py` — CORTA CADA SHAPE DE SUB BASIN
- `scripts/31_load_subbasin_shapes_into_groups.py` — CLASIFICA LOS SHAPE DE SUB BASIN
- `scripts/32_clip_dem_for_each_subbasin.py` — DEM FILLED CORTADO PARA CADA SUBCUENCA
- `scripts/33_hillshade_each_subbasin.py` — DEM SOMBRA DE CADA SUB BASSIN
- `scripts/34_style_subbasin_dems.py` — ESTILOS PARA SUB BASIN
- `scripts/35_toggle_subbasin_layers.py` — APAGO SHAPE DE SUB BASIN
- `scripts/36_clip_rivers_each_subbasin.py` — RECORTE DE RIOS DENTRO DE CADA SUB BASIN
- `scripts/37_style_subbasin_rivers.py` — ESTILOS RIOS SUB BASIN
- `scripts/38_order_subbasin_group_layers.py` — ORDEN JERARQUICO
- `scripts/39_calculate_area_perimeter.py` — AREA Y PERIMETRO
- `scripts/40_zonal_elevation_stats.py` — GENERACION DE COTAS
- `scripts/41_calculate_slopes_each_subbasin.py` — DEM CALCULO PENDIENTES
- `scripts/42_zonal_slope_stats.py` — RASTER PENDIENTES YA CALCULADAS
- `scripts/43_channel_length_each_subbasin.py` — LONGITUD AXIAL

## Citation

Please cite the Zenodo DOI associated with the archived release of this repository.

## License

This repository is intended for academic reproducibility. Add a LICENSE file before publication if a specific reuse license is required.
