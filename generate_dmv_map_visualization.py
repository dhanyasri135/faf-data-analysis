"""
DMV FAF Zone Map Visualization
Creates publication-quality static maps showing FAF zones in the Washington Metro area
using GeoPandas and Matplotlib.

This script generates side-by-side maps with full control over styling for journal publications.
"""

import geopandas as gpd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.lines import Line2D
import pandas as pd
import os
import requests
import zipfile
from io import BytesIO

# Configuration
plt.rcParams['font.family'] = 'Arial'
plt.rcParams['font.size'] = 10
plt.rcParams['axes.labelsize'] = 11
plt.rcParams['axes.titlesize'] = 12
plt.rcParams['xtick.labelsize'] = 9
plt.rcParams['ytick.labelsize'] = 9
plt.rcParams['legend.fontsize'] = 10
plt.rcParams['figure.titlesize'] = 14

# Define FAF zones for DMV area
FAF_ZONES = {
    '111': {'name': 'DC Part', 'color': '#2E86AB', 'full_name': '111-Washington DC-VA-MD-WV (DC Part)'},
    '242': {'name': 'MD Part', 'color': '#A23B72', 'full_name': '242-Washington DC-VA-MD-WV (MD Part)'},
    '513': {'name': 'VA Part', 'color': '#F18F01', 'full_name': '513-Washington DC-VA-MD-WV (VA Part)'}
}

def download_faf_shapefile():
    """
    Download FAF5 zone shapefile from official source.
    Returns path to the shapefile.
    """
    print("Downloading FAF5 zone shapefile...")
    
    # Try multiple data sources
    urls = [
        # ArcGIS REST API GeoJSON
        "https://services.arcgis.com/P3ePLMYs2RVChkJx/arcgis/rest/services/Freight_Analysis_Framework_FAF5_Regions/FeatureServer/0/query?where=1%3D1&outFields=*&f=geojson",
        # Alternative BTS source
        "https://data-usdot.opendata.arcgis.com/datasets/freight-analysis-framework-faf5-regions.geojson",
    ]
    
    for shapefile_url in urls:
        try:
            print(f"Trying: {shapefile_url[:80]}...")
            response = requests.get(shapefile_url, timeout=90)
            response.raise_for_status()
            
            # Save to local file
            output_path = os.path.join(os.path.dirname(__file__), 'faf5_zones.geojson')
            with open(output_path, 'wb') as f:
                f.write(response.content)
            
            print(f"Shapefile downloaded successfully to {output_path}")
            return output_path
        
        except Exception as e:
            print(f"Failed: {e}")
            continue
    
    print("All download attempts failed. Please manually download FAF5 zones shapefile from:")
    print("https://geodata.bts.gov/datasets/freight-analysis-framework-faf5-regions")
    return None

def load_faf_data():
    """Load and process FAF freight data for DMV zones."""
    data_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Load the data files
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
    Create a basic map showing the three DMV FAF zones with clear labels and borders.
    
    Parameters:
    -----------
    gdf_dmv : GeoDataFrame
        Filtered GeoDataFrame containing only DMV zones
    output_path : str
        Path to save the output figure
    """
    fig, ax = plt.subplots(1, 1, figsize=(10, 8), dpi=300)
    
    # Plot each zone with specific colors
    for idx, row in gdf_dmv.iterrows():
        zone_code = str(row['Faf_Zone_I'])
        if zone_code in FAF_ZONES:
            gdf_dmv[gdf_dmv['Faf_Zone_I'] == row['Faf_Zone_I']].plot(
                ax=ax,
                color=FAF_ZONES[zone_code]['color'],
                edgecolor='black',
                linewidth=1.5,
                alpha=0.7
            )
    
    # Add zone labels at centroids
    for idx, row in gdf_dmv.iterrows():
        zone_code = str(row['Faf_Zone_I'])
        if zone_code in FAF_ZONES:
            centroid = row.geometry.centroid
            ax.annotate(
                FAF_ZONES[zone_code]['name'],
                xy=(centroid.x, centroid.y),
                xytext=(0, 0),
                textcoords='offset points',
                ha='center',
                va='center',
                fontsize=12,
                fontweight='bold',
                color='white',
                bbox=dict(boxstyle='round,pad=0.5', facecolor='black', alpha=0.7, edgecolor='none')
            )
    
    # Create legend
    legend_elements = [
        mpatches.Patch(facecolor=FAF_ZONES[code]['color'], edgecolor='black', 
                      label=FAF_ZONES[code]['name'], alpha=0.7)
        for code in FAF_ZONES.keys()
    ]
    
    ax.legend(
        handles=legend_elements,
        loc='upper right',
        frameon=True,
        fancybox=True,
        shadow=True,
        title='FAF Zones'
    )
    
    # Styling
    ax.set_title('Washington DC Metro Area (DMV)\nFreight Analysis Framework (FAF) Zones', 
                 fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('Longitude', fontsize=11)
    ax.set_ylabel('Latitude', fontsize=11)
    ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
    ax.set_aspect('equal')
    
    # Remove top and right spines for cleaner look
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    plt.tight_layout()
    
    # Save figure
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    print(f"Basic map saved to {output_path}")
    
    plt.close()

def create_comparison_maps(gdf_dmv, faf_data, output_path='Final_Project_Outputs/Visualizations/dmv_comparison_maps.png'):
    """
    Create side-by-side comparison maps showing different metrics.
    
    Parameters:
    -----------
    gdf_dmv : GeoDataFrame
        Filtered GeoDataFrame containing only DMV zones
    faf_data : DataFrame
        FAF freight data with metrics
    output_path : str
        Path to save the output figure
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
        linewidth=1.5,
        legend=True,
        legend_kwds={'label': 'Exports (thousand tons)', 'shrink': 0.8}
    )
    
    # Add labels
    for idx, row in gdf_with_data.iterrows():
        centroid = row.geometry.centroid
        zone_code = str(row['Faf_Zone_I'])
        if zone_code in FAF_ZONES:
            exports = row['Total Exports (thousand tons)']
            ax1.annotate(
                f"{FAF_ZONES[zone_code]['name']}\n{exports:,.0f}",
                xy=(centroid.x, centroid.y),
                ha='center',
                va='center',
                fontsize=10,
                fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.5', facecolor='white', alpha=0.8, edgecolor='black')
            )
    
    ax1.set_title('Total Exports by FAF Zone\n(2017, thousand tons)', 
                  fontsize=12, fontweight='bold', pad=15)
    ax1.set_xlabel('Longitude', fontsize=10)
    ax1.set_ylabel('Latitude', fontsize=10)
    ax1.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
    ax1.set_aspect('equal')
    
    # Map 2: Imports
    ax2 = axes[1]
    gdf_with_data.plot(
        column='Total Imports (thousand tons)',
        ax=ax2,
        cmap='YlGnBu',
        edgecolor='black',
        linewidth=1.5,
        legend=True,
        legend_kwds={'label': 'Imports (thousand tons)', 'shrink': 0.8}
    )
    
    # Add labels
    for idx, row in gdf_with_data.iterrows():
        centroid = row.geometry.centroid
        zone_code = str(row['Faf_Zone_I'])
        if zone_code in FAF_ZONES:
            imports = row['Total Imports (thousand tons)']
            ax2.annotate(
                f"{FAF_ZONES[zone_code]['name']}\n{imports:,.0f}",
                xy=(centroid.x, centroid.y),
                ha='center',
                va='center',
                fontsize=10,
                fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.5', facecolor='white', alpha=0.8, edgecolor='black')
            )
    
    ax2.set_title('Total Imports by FAF Zone\n(2017, thousand tons)', 
                  fontsize=12, fontweight='bold', pad=15)
    ax2.set_xlabel('Longitude', fontsize=10)
    ax2.set_ylabel('Latitude', fontsize=10)
    ax2.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
    ax2.set_aspect('equal')
    
    # Overall title
    fig.suptitle('Washington DC Metro Area (DMV) - Freight Flow Comparison', 
                 fontsize=14, fontweight='bold', y=0.98)
    
    plt.tight_layout()
    
    # Save figure
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    print(f"Comparison maps saved to {output_path}")
    
    plt.close()

def create_flow_intensity_map(gdf_dmv, faf_data, output_path='Final_Project_Outputs/Visualizations/dmv_flow_intensity_map.png'):
    """
    Create a map showing total freight flow intensity (imports + exports).
    
    Parameters:
    -----------
    gdf_dmv : GeoDataFrame
        Filtered GeoDataFrame containing only DMV zones
    faf_data : DataFrame
        FAF freight data with metrics
    output_path : str
        Path to save the output figure
    """
    # Merge spatial data with freight data
    gdf_dmv['Zone_Code'] = gdf_dmv['Faf_Zone_I'].astype(str)
    gdf_with_data = gdf_dmv.merge(faf_data, on='Zone_Code', how='left')
    
    # Create figure
    fig, ax = plt.subplots(1, 1, figsize=(12, 9), dpi=300)
    
    # Plot with graduated colors based on total flow
    gdf_with_data.plot(
        column='Total Flow',
        ax=ax,
        cmap='RdYlGn_r',
        edgecolor='black',
        linewidth=2,
        legend=True,
        legend_kwds={
            'label': 'Total Freight Flow (thousand tons)',
            'shrink': 0.7,
            'orientation': 'horizontal',
            'pad': 0.05
        }
    )
    
    # Add detailed labels
    for idx, row in gdf_with_data.iterrows():
        centroid = row.geometry.centroid
        zone_code = str(row['Faf_Zone_I'])
        if zone_code in FAF_ZONES:
            total_flow = row['Total Flow']
            exports = row['Total Exports (thousand tons)']
            imports = row['Total Imports (thousand tons)']
            
            label_text = (f"{FAF_ZONES[zone_code]['name']}\n"
                         f"Total: {total_flow:,.0f}\n"
                         f"Exports: {exports:,.0f}\n"
                         f"Imports: {imports:,.0f}")
            
            ax.annotate(
                label_text,
                xy=(centroid.x, centroid.y),
                ha='center',
                va='center',
                fontsize=9,
                fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.7', facecolor='white', alpha=0.9, edgecolor='black', linewidth=1.5)
            )
    
    # Styling
    ax.set_title('Washington DC Metro Area (DMV)\nTotal Freight Flow Intensity (2017)', 
                 fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('Longitude', fontsize=11)
    ax.set_ylabel('Latitude', fontsize=11)
    ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
    ax.set_aspect('equal')
    
    # Add north arrow
    x, y, arrow_length = 0.95, 0.95, 0.08
    ax.annotate('N', xy=(x, y), xytext=(x, y-arrow_length),
                arrowprops=dict(facecolor='black', width=4, headwidth=10),
                ha='center', va='center', fontsize=14, fontweight='bold',
                xycoords=ax.transAxes)
    
    # Add scale note
    ax.text(0.02, 0.02, 'Source: Freight Analysis Framework (FAF) 2017 Data',
            transform=ax.transAxes, fontsize=8, style='italic',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    
    # Save figure
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    print(f"Flow intensity map saved to {output_path}")
    
    plt.close()

def main():
    """Main function to generate all DMV maps."""
    print("=" * 60)
    print("DMV FAF Zone Map Visualization Generator")
    print("=" * 60)
    
    # Step 1: Try to load existing shapefile or download
    shapefile_path = os.path.join(os.path.dirname(__file__), 'faf5_zones.geojson')
    
    if not os.path.exists(shapefile_path):
        print("\nFAF5 shapefile not found locally. Attempting download...")
        shapefile_path = download_faf_shapefile()
        
        if shapefile_path is None:
            print("\nFailed to download shapefile automatically.")
            print("Please download manually from:")
            print("https://geodata.bts.gov/datasets/freight-analysis-framework-faf5-regions")
            print("Save as 'faf5_zones.geojson' in the script directory.")
            return
    
    # Step 2: Load shapefile
    print(f"\nLoading FAF5 zones from {shapefile_path}...")
    try:
        gdf = gpd.read_file(shapefile_path)
        print(f"Loaded {len(gdf)} FAF zones")
        
        # Check column names
        print(f"Available columns: {gdf.columns.tolist()}")
        
        # Try to identify the FAF zone ID column
        zone_col = None
        for col in ['Faf_Zone_I', 'FAF_Zone_ID', 'FAFID', 'Zone_ID', 'ID']:
            if col in gdf.columns:
                zone_col = col
                break
        
        if zone_col is None:
            print("Warning: Could not identify FAF zone ID column automatically.")
            print("Available columns:", gdf.columns.tolist())
            print("Please specify the correct column name in the script.")
            return
        
        # Rename for consistency
        if zone_col != 'Faf_Zone_I':
            gdf = gdf.rename(columns={zone_col: 'Faf_Zone_I'})
        
        # Ensure zone codes are strings
        gdf['Faf_Zone_I'] = gdf['Faf_Zone_I'].astype(str)
        
    except Exception as e:
        print(f"Error loading shapefile: {e}")
        return
    
    # Step 3: Filter for DMV zones (111, 242, 513)
    print("\nFiltering for DMV zones (111, 242, 513)...")
    gdf_dmv = gdf[gdf['Faf_Zone_I'].isin(['111', '242', '513'])].copy()
    
    if len(gdf_dmv) == 0:
        print("Warning: No DMV zones found in shapefile.")
        print("Available zone codes:", sorted(gdf['Faf_Zone_I'].unique()))
        return
    
    print(f"Found {len(gdf_dmv)} DMV zones")
    
    # Step 4: Load FAF freight data
    print("\nLoading FAF freight data...")
    faf_data = load_faf_data()
    
    if faf_data is None:
        print("Warning: Could not load freight data. Creating basic map only.")
        create_basic_dmv_map(gdf_dmv)
        return
    
    print("\nFAF Data Summary:")
    print(faf_data)
    
    # Step 5: Generate visualizations
    print("\nGenerating visualizations...")
    print("-" * 60)
    
    # Basic map
    print("1. Creating basic DMV zones map...")
    create_basic_dmv_map(gdf_dmv)
    
    # Comparison maps
    print("2. Creating side-by-side comparison maps...")
    create_comparison_maps(gdf_dmv, faf_data)
    
    # Flow intensity map
    print("3. Creating flow intensity map...")
    create_flow_intensity_map(gdf_dmv, faf_data)
    
    print("\n" + "=" * 60)
    print("All visualizations generated successfully!")
    print("Output location: Final_Project_Outputs/Visualizations/")
    print("=" * 60)

if __name__ == "__main__":
    main()
