# DMV FAF Zone Map Visualization

This project creates publication-quality static maps showing the Freight Analysis Framework (FAF) zones in the Washington DC Metro Area (DMV) using GeoPandas and Matplotlib.

## Overview

The visualization suite includes:

1. **Basic Zone Map** - Shows the three DMV FAF zones with distinct colors and labels
2. **Comparison Maps** - Side-by-side maps comparing exports and imports
3. **Flow Intensity Map** - Combined visualization showing total freight flow
4. **Data Summary Charts** - Bar chart comparisons of the three zones

## FAF Zones Included

- **Zone 111**: Washington DC-VA-MD-WV (DC Part)
- **Zone 242**: Washington DC-VA-MD-WV (MD Part)
- **Zone 513**: Washington DC-VA-MD-WV (VA Part)

## Generated Files

All visualizations are saved to `Final_Project_Outputs/Visualizations/`:

- `dmv_faf_zones_map.png` - Basic zone map
- `dmv_comparison_maps.png` - Side-by-side exports/imports comparison
- `dmv_flow_intensity_map.png` - Total flow intensity map
- `dmv_data_summary.png` - Bar chart comparisons

## Scripts

### Current Implementation

**`generate_dmv_map_simplified.py`** - Uses simplified geometries for quick visualization
- ✅ Ready to use immediately
- ✅ Creates publication-quality maps
- ⚠️ Uses approximate zone boundaries

### Production Version

**`generate_dmv_map_visualization.py`** - Uses official FAF5 shapefiles
- Requires FAF5 zone shapefile download
- Provides accurate geographic boundaries
- Recommended for final publication

## Installation

### Required Packages

```bash
pip install geopandas matplotlib pandas requests shapely
```

Or install all at once:
```bash
pip install -r requirements.txt
```

## Usage

### Quick Start (Simplified Version)

```bash
python generate_dmv_map_simplified.py
```

This will:
1. Create simplified zone geometries
2. Load FAF freight data from CSV files
3. Generate all four visualization types
4. Save maps to `Final_Project_Outputs/Visualizations/`

### Production Version (With Official Shapefiles)

1. **Download FAF5 Shapefiles:**

   Option A - Automatic Download (may not work due to access restrictions):
   ```bash
   python generate_dmv_map_visualization.py
   ```

   Option B - Manual Download:
   - Visit: https://geodata.bts.gov/datasets/freight-analysis-framework-faf5-regions
   - Download as GeoJSON
   - Save as `faf5_zones.geojson` in the project directory

2. **Run the script:**
   ```bash
   python generate_dmv_map_visualization.py
   ```

## Features

### Publication-Quality Styling

- **High Resolution**: 300 DPI output suitable for journals
- **Professional Fonts**: Arial font family with optimized sizes
- **Clean Aesthetics**: Grid lines, legends, and labels optimized for clarity
- **Journal-Style**: Follows academic publication standards

### Customization Options

The scripts include extensive customization options:

```python
# Color schemes for each zone
FAF_ZONES_INFO = {
    '111': {'color': '#2E86AB', 'name': 'DC Part'},
    '242': {'color': '#A23B72', 'name': 'MD Part'},
    '513': {'color': '#F18F01', 'name': 'VA Part'}
}

# Matplotlib styling
plt.rcParams['font.family'] = 'Arial'
plt.rcParams['figure.dpi'] = 300
```

### Map Components

Each map includes:
- ✅ Zone boundaries with distinct colors
- ✅ Labels with data values
- ✅ North arrow
- ✅ Scale information
- ✅ Source citations
- ✅ Legends with proper formatting
- ✅ Grid lines for spatial reference

## Data Sources

### Freight Data
- Located in `Raw_Data/` directory
- Files: `faf_selected_subset_Exports.csv`, `faf_selected_subset_Imports.csv`
- Year: 2017
- Units: Thousand tons

### Spatial Data
- **Simplified Version**: Approximate polygons based on zone extents
- **Production Version**: Official FAF5 zones from Bureau of Transportation Statistics

## Customization

### Changing Colors

Edit the `FAF_ZONES_INFO` dictionary:

```python
FAF_ZONES_INFO = {
    '111': {'color': '#YourColor', ...},
    '242': {'color': '#YourColor', ...},
    '513': {'color': '#YourColor', ...}
}
```

### Adjusting Map Extent

Modify the coordinate ranges in the polygon definitions (simplified version):

```python
'coords': [(lon_min, lat_min), (lon_min, lat_max), ...]
```

### Changing Output Resolution

```python
fig.savefig(output_path, dpi=600)  # Change from 300 to 600 for higher resolution
```

### Modifying Labels

Edit the annotation text in each function:

```python
ax.annotate(
    f"{zone_name}\n{value:,.0f}",  # Customize format string
    xy=(x, y),
    fontsize=11,  # Adjust size
    ...
)
```

## Comparison with Other Visualization Tools

### GeoPandas + Matplotlib (Current Implementation)
✅ **Advantages:**
- Full control over styling
- Perfect for static publication figures
- No dependencies on external services
- Reproducible results
- Easy to customize
- Suitable for academic papers

❌ **Limitations:**
- Not interactive
- Requires shapefile data
- Steeper learning curve

### Alternative Tools

**Folium** (Interactive HTML maps):
- Best for: Web-based presentations
- Not ideal for: Journal publications

**Plotly** (Interactive visualizations):
- Best for: Online dashboards
- Not ideal for: Static paper figures

**ArcGIS/QGIS** (Desktop GIS):
- Best for: Complex spatial analysis
- Not ideal for: Reproducible scripting

## Troubleshooting

### Issue: "Cannot download shapefile"
**Solution:** Manually download from https://geodata.bts.gov/datasets/freight-analysis-framework-faf5-regions

### Issue: "Module not found: geopandas"
**Solution:** 
```bash
pip install geopandas
# If installation fails, try:
conda install geopandas
```

### Issue: "No zones found in shapefile"
**Solution:** Check that zone ID column matches expected format. Update `zone_col` variable in script.

### Issue: "Font warnings"
**Solution:** Change font family to one available on your system:
```python
plt.rcParams['font.family'] = 'DejaVu Sans'  # or 'Times New Roman'
```

## Output Examples

### Basic Zone Map
Shows the three FAF zones with:
- Distinct colors for each zone
- Clear labels
- Legend with full zone names
- North arrow and grid

### Comparison Maps
Side-by-side visualization showing:
- Exports by zone (left panel, warm colors)
- Imports by zone (right panel, cool colors)
- Quantitative values labeled on each zone

### Flow Intensity Map
Single map showing:
- Total freight flow (exports + imports)
- Color gradient indicating intensity
- Detailed statistics for each zone

### Data Summary Charts
Bar charts comparing:
- Total exports across zones
- Total imports across zones
- Total freight flow across zones

## Future Enhancements

Potential additions:
- [ ] Temporal comparison (2017 vs 2022)
- [ ] Commodity-specific maps
- [ ] Trade flow arrows between zones
- [ ] Intra-regional flow visualization
- [ ] Combined map + chart layouts
- [ ] Export to multiple formats (SVG, PDF, EPS)

## Citation

When using these visualizations in publications, cite:

```
Data Source: Freight Analysis Framework (FAF5), 
Bureau of Transportation Statistics, U.S. Department of Transportation, 2017.
```

## License

This visualization code is provided for academic and research purposes.

## Contact

For questions or issues, please refer to the project documentation or contact the research team.

---

**Last Updated:** January 2026
**Version:** 1.0
