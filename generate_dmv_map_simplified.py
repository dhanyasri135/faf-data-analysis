"""
DMV FAF Zone Map Visualization - Simplified Version
Creates publication-quality static maps using approximate geometries for the DMV area.

This version creates maps using simplified state boundaries as a demonstration.
For production use, download the official FAF5 shapefile.
"""

import geopandas as gpd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Rectangle
from shapely.geometry import Polygon, Point
import pandas as pd
import os

# Configuration for publication-quality figures
plt.rcParams['font.family'] = 'Arial'
plt.rcParams['font.size'] = 10
plt.rcParams['axes.labelsize'] = 11
plt.rcParams['axes.titlesize'] = 12
plt.rcParams['xtick.labelsize'] = 9
plt.rcParams['ytick.labelsize'] = 9
plt.rcParams['legend.fontsize'] = 10
plt.rcParams['figure.titlesize'] = 14

# Define FAF zones for DMV area with approximate coordinates
FAF_ZONES_INFO = {
    '111': {
        'name': 'DC Part',
        'color': '#2E86AB',
        'full_name': '111-Washington DC-VA-MD-WV (DC Part)',
        # Approximate polygon for DC metro area (DC portion)
        'coords': [(-77.12, 38.79), (-77.12, 39.00), (-76.91, 39.00), (-76.91, 38.79), (-77.12, 38.79)]
    },
    '242': {
        'name': 'MD Part',
        'color': '#A23B72',
        'full_name': '242-Washington DC-VA-MD-WV (MD Part)',
        # Approximate polygon for MD portion of DMV
        'coords': [(-77.50, 38.90), (-77.50, 39.40), (-76.70, 39.40), (-76.70, 38.90), (-77.50, 38.90)]
    },
    '513': {
        'name': 'VA Part',
        'color': '#F18F01',
        'full_name': '513-Washington DC-VA-MD-WV (VA Part)',
        # Approximate polygon for VA portion of DMV
        'coords': [(-77.70, 38.40), (-77.70, 38.90), (-76.90, 38.90), (-76.90, 38.40), (-77.70, 38.40)]
    }
}

def create_dmv_geodataframe():
    """
    Create a GeoDataFrame with approximate DMV zone geometries.
    Note: These are simplified representations for visualization purposes.
    """
    geometries = []
    zone_ids = []
    zone_names = []
    
    for zone_id, info in FAF_ZONES_INFO.items():
        polygon = Polygon(info['coords'])
        geometries.append(polygon)
        zone_ids.append(zone_id)
        zone_names.append(info['name'])
    
    gdf = gpd.GeoDataFrame({
        'Faf_Zone_I': zone_ids,
        'Zone_Name': zone_names,
        'geometry': geometries
    }, crs='EPSG:4326')
    
    return gdf

def load_faf_data():
    """Load and process FAF freight data for DMV zones."""
    data_dir = os.path.dirname(os.path.abspath(__file__))
    
    try:
        exports_df = pd.read_csv(os.path.join(data_dir, 'Raw_Data', 'faf_selected_subset_Exports.csv'))
        imports_df = pd.read_csv(os.path.join(data_dir, 'Raw_Data', 'faf_selected_subset_Imports.csv'))
        
        # Calculate total exports by zone
        exports_by_zone = exports_df.groupby('dms_orig')['thousand tons in 2017'].sum().reset_index()
        exports_by_zone.columns = ['FAF Zone', 'Total Exports (thousand tons)']
        
        # Calculate total imports by zone
        imports_by_zone = imports_df.groupby('dms_dest')['thousand tons in 2017'].sum().reset_index()
        imports_by_zone.columns = ['FAF Zone', 'Total Imports (thousand tons)']
        
        # Merge data
        faf_data = exports_by_zone.merge(imports_by_zone, on='FAF Zone', how='outer').fillna(0)
        
        # Calculate total flow
        faf_data['Total Flow'] = faf_data['Total Exports (thousand tons)'] + faf_data['Total Imports (thousand tons)']
        
        # Extract FAF zone code (first 3 digits)
        faf_data['Zone_Code'] = faf_data['FAF Zone'].str.extract(r'^(\d+)-')[0]
        
        return faf_data
    
    except Exception as e:
        print(f"Error loading FAF data: {e}")
        return None

def create_basic_dmv_map(gdf_dmv, output_path='Final_Project_Outputs/Visualizations/dmv_faf_zones_map.png'):
    """
    Create a basic map showing the three DMV FAF zones.
    """
    fig, ax = plt.subplots(1, 1, figsize=(10, 8), dpi=300)
    
    # Plot each zone with specific colors
    for idx, row in gdf_dmv.iterrows():
        zone_code = str(row['Faf_Zone_I'])
        if zone_code in FAF_ZONES_INFO:
            gdf_dmv[gdf_dmv['Faf_Zone_I'] == zone_code].plot(
                ax=ax,
                color=FAF_ZONES_INFO[zone_code]['color'],
                edgecolor='black',
                linewidth=2,
                alpha=0.7
            )
    
    # Add zone labels at centroids
    for idx, row in gdf_dmv.iterrows():
        zone_code = str(row['Faf_Zone_I'])
        if zone_code in FAF_ZONES_INFO:
            centroid = row.geometry.centroid
            ax.annotate(
                FAF_ZONES_INFO[zone_code]['name'],
                xy=(centroid.x, centroid.y),
                ha='center',
                va='center',
                fontsize=13,
                fontweight='bold',
                color='white',
                bbox=dict(boxstyle='round,pad=0.7', facecolor='black', alpha=0.8, edgecolor='white', linewidth=2)
            )
    
    # Create legend
    legend_elements = [
        mpatches.Patch(
            facecolor=FAF_ZONES_INFO[code]['color'],
            edgecolor='black',
            label=f"{FAF_ZONES_INFO[code]['name']}\n({FAF_ZONES_INFO[code]['full_name'].split('(')[1].rstrip(')')})",
            alpha=0.7,
            linewidth=1.5
        )
        for code in FAF_ZONES_INFO.keys()
    ]
    
    ax.legend(
        handles=legend_elements,
        loc='upper left',
        frameon=True,
        fancybox=True,
        shadow=True,
        title='FAF Zones',
        title_fontsize=11,
        fontsize=9
    )
    
    # Styling
    ax.set_title('Washington DC Metro Area (DMV)\nFreight Analysis Framework (FAF5) Zones',
                 fontsize=15, fontweight='bold', pad=20)
    ax.set_xlabel('Longitude (°W)', fontsize=11, fontweight='bold')
    ax.set_ylabel('Latitude (°N)', fontsize=11, fontweight='bold')
    ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5, color='gray')
    ax.set_aspect('equal')
    
    # Add north arrow
    x, y, arrow_length = 0.05, 0.92, 0.05
    ax.annotate('N', xy=(x, y), xytext=(x, y-arrow_length),
                arrowprops=dict(facecolor='black', width=3, headwidth=8, headlength=10),
                ha='center', va='center', fontsize=12, fontweight='bold',
                xycoords=ax.transAxes)
    
    # Add note
    ax.text(0.02, 0.02,
            'Note: Approximate zone boundaries for visualization\nSource: FAF5 Database, 2017 Data',
            transform=ax.transAxes, fontsize=7, style='italic',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='lightyellow', alpha=0.8, edgecolor='gray'),
            verticalalignment='bottom')
    
    plt.tight_layout()
    
    # Save figure
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white', edgecolor='none')
    print(f"✓ Basic map saved to {output_path}")
    
    plt.close()

def create_comparison_maps(gdf_dmv, faf_data, output_path='Final_Project_Outputs/Visualizations/dmv_comparison_maps.png'):
    """
    Create side-by-side comparison maps showing exports vs imports.
    """
    # Merge spatial data with freight data
    gdf_dmv['Zone_Code'] = gdf_dmv['Faf_Zone_I'].astype(str)
    gdf_with_data = gdf_dmv.merge(faf_data, on='Zone_Code', how='left')
    
    # Create figure with subplots
    fig, axes = plt.subplots(1, 2, figsize=(16, 7), dpi=300)
    
    # Map 1: Exports
    ax1 = axes[0]
    gdf_with_data.plot(
        column='Total Exports (thousand tons)',
        ax=ax1,
        cmap='YlOrRd',
        edgecolor='black',
        linewidth=2,
        legend=True,
        legend_kwds={'label': 'Exports (thousand tons)', 'shrink': 0.7, 'aspect': 15}
    )
    
    # Add labels for Map 1
    for idx, row in gdf_with_data.iterrows():
        centroid = row.geometry.centroid
        zone_code = str(row['Faf_Zone_I'])
        if zone_code in FAF_ZONES_INFO:
            exports = row['Total Exports (thousand tons)']
            ax1.annotate(
                f"{FAF_ZONES_INFO[zone_code]['name']}\n{exports:,.0f}",
                xy=(centroid.x, centroid.y),
                ha='center',
                va='center',
                fontsize=11,
                fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.6', facecolor='white', alpha=0.9, edgecolor='black', linewidth=1.5)
            )
    
    ax1.set_title('Total Exports by FAF Zone\n(2017, thousand tons)',
                  fontsize=13, fontweight='bold', pad=15)
    ax1.set_xlabel('Longitude (°W)', fontsize=10)
    ax1.set_ylabel('Latitude (°N)', fontsize=10)
    ax1.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
    ax1.set_aspect('equal')
    
    # Map 2: Imports
    ax2 = axes[1]
    gdf_with_data.plot(
        column='Total Imports (thousand tons)',
        ax=ax2,
        cmap='YlGnBu',
        edgecolor='black',
        linewidth=2,
        legend=True,
        legend_kwds={'label': 'Imports (thousand tons)', 'shrink': 0.7, 'aspect': 15}
    )
    
    # Add labels for Map 2
    for idx, row in gdf_with_data.iterrows():
        centroid = row.geometry.centroid
        zone_code = str(row['Faf_Zone_I'])
        if zone_code in FAF_ZONES_INFO:
            imports = row['Total Imports (thousand tons)']
            ax2.annotate(
                f"{FAF_ZONES_INFO[zone_code]['name']}\n{imports:,.0f}",
                xy=(centroid.x, centroid.y),
                ha='center',
                va='center',
                fontsize=11,
                fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.6', facecolor='white', alpha=0.9, edgecolor='black', linewidth=1.5)
            )
    
    ax2.set_title('Total Imports by FAF Zone\n(2017, thousand tons)',
                  fontsize=13, fontweight='bold', pad=15)
    ax2.set_xlabel('Longitude (°W)', fontsize=10)
    ax2.set_ylabel('Latitude (°N)', fontsize=10)
    ax2.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
    ax2.set_aspect('equal')
    
    # Overall title
    fig.suptitle('Washington DC Metro Area (DMV) - Freight Flow Comparison',
                 fontsize=16, fontweight='bold', y=0.98)
    
    plt.tight_layout()
    
    # Save figure
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    print(f"✓ Comparison maps saved to {output_path}")
    
    plt.close()

def create_flow_intensity_map(gdf_dmv, faf_data, output_path='Final_Project_Outputs/Visualizations/dmv_flow_intensity_map.png'):
    """
    Create a map showing total freight flow intensity.
    """
    # Merge spatial data with freight data
    gdf_dmv['Zone_Code'] = gdf_dmv['Faf_Zone_I'].astype(str)
    gdf_with_data = gdf_dmv.merge(faf_data, on='Zone_Code', how='left')
    
    # Create figure
    fig, ax = plt.subplots(1, 1, figsize=(12, 9), dpi=300)
    
    # Plot with graduated colors
    gdf_with_data.plot(
        column='Total Flow',
        ax=ax,
        cmap='RdYlGn_r',
        edgecolor='black',
        linewidth=2.5,
        legend=True,
        legend_kwds={
            'label': 'Total Freight Flow (thousand tons)',
            'shrink': 0.6,
            'orientation': 'horizontal',
            'pad': 0.05,
            'aspect': 25
        }
    )
    
    # Add detailed labels
    for idx, row in gdf_with_data.iterrows():
        centroid = row.geometry.centroid
        zone_code = str(row['Faf_Zone_I'])
        if zone_code in FAF_ZONES_INFO:
            total_flow = row['Total Flow']
            exports = row['Total Exports (thousand tons)']
            imports = row['Total Imports (thousand tons)']
            
            label_text = (f"{FAF_ZONES_INFO[zone_code]['name']}\n"
                         f"━━━━━━━━━━━\n"
                         f"Total: {total_flow:,.0f}\n"
                         f"Exports: {exports:,.0f}\n"
                         f"Imports: {imports:,.0f}")
            
            ax.annotate(
                label_text,
                xy=(centroid.x, centroid.y),
                ha='center',
                va='center',
                fontsize=9.5,
                fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.8', facecolor='white', alpha=0.95,
                         edgecolor='black', linewidth=2)
            )
    
    # Styling
    ax.set_title('Washington DC Metro Area (DMV)\nTotal Freight Flow Intensity (2017)',
                 fontsize=15, fontweight='bold', pad=20)
    ax.set_xlabel('Longitude (°W)', fontsize=11, fontweight='bold')
    ax.set_ylabel('Latitude (°N)', fontsize=11, fontweight='bold')
    ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5, color='gray')
    ax.set_aspect('equal')
    
    # Add north arrow
    x, y, arrow_length = 0.95, 0.95, 0.06
    ax.annotate('N', xy=(x, y), xytext=(x, y-arrow_length),
                arrowprops=dict(facecolor='black', width=4, headwidth=10, headlength=12),
                ha='center', va='center', fontsize=14, fontweight='bold',
                xycoords=ax.transAxes)
    
    # Add source note
    ax.text(0.02, 0.02,
            'Source: Freight Analysis Framework (FAF5) 2017 Data\nNote: Approximate zone boundaries for visualization',
            transform=ax.transAxes, fontsize=8, style='italic',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='lightyellow', alpha=0.8, edgecolor='gray'))
    
    plt.tight_layout()
    
    # Save figure
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    print(f"✓ Flow intensity map saved to {output_path}")
    
    plt.close()

def create_data_summary_figure(faf_data, output_path='Final_Project_Outputs/Visualizations/dmv_data_summary.png'):
    """
    Create a summary figure with bar charts comparing the three zones.
    """
    fig, axes = plt.subplots(1, 3, figsize=(16, 5), dpi=300)
    
    # Prepare data
    zones = []
    exports = []
    imports = []
    total_flows = []
    
    for _, row in faf_data.iterrows():
        zone_code = row['Zone_Code']
        if zone_code in FAF_ZONES_INFO:
            zones.append(FAF_ZONES_INFO[zone_code]['name'])
            exports.append(row['Total Exports (thousand tons)'])
            imports.append(row['Total Imports (thousand tons)'])
            total_flows.append(row['Total Flow'])
    
    colors = [FAF_ZONES_INFO[code]['color'] for code in FAF_ZONES_INFO.keys()]
    
    # Chart 1: Exports
    ax1 = axes[0]
    bars1 = ax1.bar(zones, exports, color=colors, edgecolor='black', linewidth=1.5, alpha=0.8)
    ax1.set_title('Total Exports by Zone', fontsize=12, fontweight='bold', pad=10)
    ax1.set_ylabel('Thousand Tons', fontsize=10, fontweight='bold')
    ax1.grid(True, alpha=0.3, axis='y', linestyle='--')
    
    # Add value labels on bars
    for bar in bars1:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:,.0f}',
                ha='center', va='bottom', fontsize=9, fontweight='bold')
    
    # Chart 2: Imports
    ax2 = axes[1]
    bars2 = ax2.bar(zones, imports, color=colors, edgecolor='black', linewidth=1.5, alpha=0.8)
    ax2.set_title('Total Imports by Zone', fontsize=12, fontweight='bold', pad=10)
    ax2.set_ylabel('Thousand Tons', fontsize=10, fontweight='bold')
    ax2.grid(True, alpha=0.3, axis='y', linestyle='--')
    
    for bar in bars2:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:,.0f}',
                ha='center', va='bottom', fontsize=9, fontweight='bold')
    
    # Chart 3: Total Flow
    ax3 = axes[2]
    bars3 = ax3.bar(zones, total_flows, color=colors, edgecolor='black', linewidth=1.5, alpha=0.8)
    ax3.set_title('Total Freight Flow by Zone', fontsize=12, fontweight='bold', pad=10)
    ax3.set_ylabel('Thousand Tons', fontsize=10, fontweight='bold')
    ax3.grid(True, alpha=0.3, axis='y', linestyle='--')
    
    for bar in bars3:
        height = bar.get_height()
        ax3.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:,.0f}',
                ha='center', va='bottom', fontsize=9, fontweight='bold')
    
    # Overall title
    fig.suptitle('DMV Area - Freight Analysis Summary (2017)',
                 fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    
    # Save
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    print(f"✓ Data summary figure saved to {output_path}")
    
    plt.close()

def main():
    """Main function to generate all DMV visualizations."""
    print("=" * 70)
    print(" DMV FAF Zone Map Visualization Generator")
    print(" Publication-Quality Maps for Academic Papers")
    print("=" * 70)
    print()
    
    # Create simplified DMV geodataframe
    print("Creating DMV zone geometries...")
    gdf_dmv = create_dmv_geodataframe()
    print(f"✓ Created {len(gdf_dmv)} zone geometries")
    print()
    
    # Load FAF data
    print("Loading FAF freight data...")
    faf_data = load_faf_data()
    
    if faf_data is None:
        print("⚠ Warning: Could not load freight data. Creating basic map only.")
        create_basic_dmv_map(gdf_dmv)
        return
    
    print("✓ Freight data loaded successfully")
    print()
    print("FAF Data Summary:")
    print("-" * 70)
    for _, row in faf_data.iterrows():
        zone_code = row['Zone_Code']
        if zone_code in FAF_ZONES_INFO:
            print(f"  {FAF_ZONES_INFO[zone_code]['name']:12} | "
                  f"Exports: {row['Total Exports (thousand tons)']:>10,.0f} | "
                  f"Imports: {row['Total Imports (thousand tons)']:>10,.0f} | "
                  f"Total: {row['Total Flow']:>10,.0f}")
    print("-" * 70)
    print()
    
    # Generate visualizations
    print("Generating visualizations...")
    print("-" * 70)
    
    print("1. Creating basic DMV zones map...")
    create_basic_dmv_map(gdf_dmv)
    
    print("2. Creating side-by-side comparison maps...")
    create_comparison_maps(gdf_dmv, faf_data)
    
    print("3. Creating flow intensity map...")
    create_flow_intensity_map(gdf_dmv, faf_data)
    
    print("4. Creating data summary charts...")
    create_data_summary_figure(faf_data)
    
    print("-" * 70)
    print()
    print("=" * 70)
    print(" ✓ All visualizations generated successfully!")
    print(" Output location: Final_Project_Outputs/Visualizations/")
    print("=" * 70)
    print()
    print("Files created:")
    print("  • dmv_faf_zones_map.png - Basic zone map")
    print("  • dmv_comparison_maps.png - Side-by-side exports/imports")
    print("  • dmv_flow_intensity_map.png - Total flow intensity")
    print("  • dmv_data_summary.png - Bar chart comparisons")
    print()

if __name__ == "__main__":
    main()
