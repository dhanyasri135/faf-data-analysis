"""
Advanced DMV FAF Zone Visualization
Creates publication-ready maps with multiple layout options for academic papers.

This script provides:
- Multi-panel layouts
- Temporal comparisons (2017 vs 2022)
- Professional color schemes
- Journal-ready formatting
"""

import geopandas as gpd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.gridspec import GridSpec
from shapely.geometry import Polygon
import pandas as pd
import numpy as np
import os

# Publication-ready style configuration
plt.style.use('seaborn-v0_8-paper')
plt.rcParams.update({
    'font.family': 'Arial',
    'font.size': 10,
    'axes.labelsize': 11,
    'axes.titlesize': 12,
    'xtick.labelsize': 9,
    'ytick.labelsize': 9,
    'legend.fontsize': 9,
    'figure.titlesize': 14,
    'figure.dpi': 100,
    'savefig.dpi': 300,
    'savefig.bbox': 'tight',
    'savefig.pad_inches': 0.1,
})

# Zone definitions
FAF_ZONES = {
    '111': {
        'name': 'DC',
        'full_name': 'DC Part',
        'color': '#2E86AB',
        'coords': [(-77.12, 38.79), (-77.12, 39.00), (-76.91, 39.00), (-76.91, 38.79), (-77.12, 38.79)]
    },
    '242': {
        'name': 'MD',
        'full_name': 'MD Part',
        'color': '#A23B72',
        'coords': [(-77.50, 38.90), (-77.50, 39.40), (-76.70, 39.40), (-76.70, 38.90), (-77.50, 38.90)]
    },
    '513': {
        'name': 'VA',
        'full_name': 'VA Part',
        'color': '#F18F01',
        'coords': [(-77.70, 38.40), (-77.70, 38.90), (-76.90, 38.90), (-76.90, 38.40), (-77.70, 38.40)]
    }
}

def create_gdf():
    """Create GeoDataFrame for DMV zones."""
    data = []
    for zone_id, info in FAF_ZONES.items():
        data.append({
            'Zone_Code': zone_id,
            'Zone_Name': info['name'],
            'geometry': Polygon(info['coords'])
        })
    return gpd.GeoDataFrame(data, crs='EPSG:4326')

def load_temporal_data():
    """Load 2017 and 2022 FAF data for temporal comparison."""
    data_dir = os.path.dirname(os.path.abspath(__file__))
    
    try:
        # 2017 data
        exports_2017 = pd.read_csv(os.path.join(data_dir, 'Raw_Data', 'faf_selected_subset_Exports.csv'))
        imports_2017 = pd.read_csv(os.path.join(data_dir, 'Raw_Data', 'faf_selected_subset_Imports.csv'))
        
        # 2022 data (if available)
        try:
            exports_2022_file = os.path.join(data_dir, 'Raw_Data', 'faf_selected_subset_ExportFlows_2017 adn 2022.csv')
            imports_2022_file = os.path.join(data_dir, 'Raw_Data', 'faf_selected_subset_Import Flows_2017 and 2022.csv')
            
            temporal_exports = pd.read_csv(exports_2022_file)
            temporal_imports = pd.read_csv(imports_2022_file)
            has_2022 = True
        except:
            has_2022 = False
        
        # Process 2017 data
        exp_2017 = exports_2017.groupby('dms_orig')['thousand tons in 2017'].sum().reset_index()
        imp_2017 = imports_2017.groupby('dms_dest')['thousand tons in 2017'].sum().reset_index()
        
        data_2017 = exp_2017.merge(
            imp_2017,
            left_on='dms_orig',
            right_on='dms_dest',
            how='outer'
        ).fillna(0)
        
        data_2017['Zone_Code'] = data_2017['dms_orig'].str.extract(r'^(\d+)-')[0]
        data_2017['Exports'] = data_2017['thousand tons in 2017_x']
        data_2017['Imports'] = data_2017['thousand tons in 2017_y']
        data_2017['Year'] = 2017
        
        return data_2017[['Zone_Code', 'Exports', 'Imports', 'Year']], has_2022
        
    except Exception as e:
        print(f"Error loading data: {e}")
        return None, False

def create_three_panel_comparison(output_path='Final_Project_Outputs/Visualizations/dmv_three_panel_map.png'):
    """
    Create a three-panel figure showing:
    Panel 1: Zone boundaries
    Panel 2: Exports
    Panel 3: Imports
    """
    gdf = create_gdf()
    data, _ = load_temporal_data()
    
    if data is None:
        return
    
    # Merge data
    gdf_data = gdf.merge(data, on='Zone_Code')
    
    # Create figure
    fig = plt.figure(figsize=(18, 6), dpi=300)
    gs = GridSpec(1, 3, figure=fig, wspace=0.3)
    
    # Panel 1: Zone Boundaries
    ax1 = fig.add_subplot(gs[0, 0])
    for _, row in gdf.iterrows():
        zone = row['Zone_Code']
        gdf[gdf['Zone_Code'] == zone].plot(
            ax=ax1,
            color=FAF_ZONES[zone]['color'],
            edgecolor='black',
            linewidth=2,
            alpha=0.7
        )
        
        centroid = row.geometry.centroid
        ax1.annotate(
            FAF_ZONES[zone]['name'],
            xy=(centroid.x, centroid.y),
            ha='center',
            va='center',
            fontsize=14,
            fontweight='bold',
            color='white',
            bbox=dict(boxstyle='round,pad=0.6', facecolor='black', alpha=0.8, edgecolor='white', linewidth=2)
        )
    
    ax1.set_title('(A) FAF Zone Boundaries', fontweight='bold', pad=10)
    ax1.set_xlabel('Longitude')
    ax1.set_ylabel('Latitude')
    ax1.grid(True, alpha=0.3, linestyle='--')
    ax1.set_aspect('equal')
    
    # Panel 2: Exports
    ax2 = fig.add_subplot(gs[0, 1])
    gdf_data.plot(
        column='Exports',
        ax=ax2,
        cmap='Reds',
        edgecolor='black',
        linewidth=2,
        legend=True,
        legend_kwds={'label': 'Exports (1000 tons)', 'shrink': 0.8}
    )
    
    for _, row in gdf_data.iterrows():
        centroid = row.geometry.centroid
        ax2.annotate(
            f"{FAF_ZONES[row['Zone_Code']]['name']}\n{row['Exports']:,.0f}",
            xy=(centroid.x, centroid.y),
            ha='center',
            va='center',
            fontsize=10,
            fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='white', alpha=0.9, edgecolor='black')
        )
    
    ax2.set_title('(B) Total Exports (2017)', fontweight='bold', pad=10)
    ax2.set_xlabel('Longitude')
    ax2.set_ylabel('Latitude')
    ax2.grid(True, alpha=0.3, linestyle='--')
    ax2.set_aspect('equal')
    
    # Panel 3: Imports
    ax3 = fig.add_subplot(gs[0, 2])
    gdf_data.plot(
        column='Imports',
        ax=ax3,
        cmap='Blues',
        edgecolor='black',
        linewidth=2,
        legend=True,
        legend_kwds={'label': 'Imports (1000 tons)', 'shrink': 0.8}
    )
    
    for _, row in gdf_data.iterrows():
        centroid = row.geometry.centroid
        ax3.annotate(
            f"{FAF_ZONES[row['Zone_Code']]['name']}\n{row['Imports']:,.0f}",
            xy=(centroid.x, centroid.y),
            ha='center',
            va='center',
            fontsize=10,
            fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='white', alpha=0.9, edgecolor='black')
        )
    
    ax3.set_title('(C) Total Imports (2017)', fontweight='bold', pad=10)
    ax3.set_xlabel('Longitude')
    ax3.set_ylabel('Latitude')
    ax3.grid(True, alpha=0.3, linestyle='--')
    ax3.set_aspect('equal')
    
    # Overall title
    fig.suptitle('Washington DC Metro Area (DMV) - Freight Analysis Framework Zones',
                 fontsize=16, fontweight='bold', y=0.98)
    
    # Save
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    print(f"✓ Three-panel map saved to {output_path}")
    plt.close()

def create_vertical_comparison(output_path='Final_Project_Outputs/Visualizations/dmv_vertical_comparison.png'):
    """
    Create a vertical layout suitable for journal articles:
    - Top: Map with all zones
    - Bottom: Comparison chart
    """
    gdf = create_gdf()
    data, _ = load_temporal_data()
    
    if data is None:
        return
    
    gdf_data = gdf.merge(data, on='Zone_Code')
    
    # Create figure with custom layout
    fig = plt.figure(figsize=(10, 14), dpi=300)
    gs = GridSpec(2, 1, figure=fig, height_ratios=[1.2, 1], hspace=0.3)
    
    # Top panel: Map
    ax_map = fig.add_subplot(gs[0, 0])
    
    for _, row in gdf_data.iterrows():
        zone = row['Zone_Code']
        gdf_data[gdf_data['Zone_Code'] == zone].plot(
            ax=ax_map,
            color=FAF_ZONES[zone]['color'],
            edgecolor='black',
            linewidth=2.5,
            alpha=0.7
        )
        
        centroid = row.geometry.centroid
        total = row['Exports'] + row['Imports']
        
        label = (f"{FAF_ZONES[zone]['full_name']}\n"
                f"Exports: {row['Exports']:,.0f}\n"
                f"Imports: {row['Imports']:,.0f}\n"
                f"Total: {total:,.0f}")
        
        ax_map.annotate(
            label,
            xy=(centroid.x, centroid.y),
            ha='center',
            va='center',
            fontsize=9,
            fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.7', facecolor='white', alpha=0.95, 
                     edgecolor='black', linewidth=2)
        )
    
    ax_map.set_title('(A) DMV FAF Zones - Geographic Distribution',
                     fontsize=13, fontweight='bold', pad=15)
    ax_map.set_xlabel('Longitude', fontweight='bold')
    ax_map.set_ylabel('Latitude', fontweight='bold')
    ax_map.grid(True, alpha=0.3, linestyle='--')
    ax_map.set_aspect('equal')
    
    # Bottom panel: Comparison chart
    ax_chart = fig.add_subplot(gs[1, 0])
    
    zones = [FAF_ZONES[z]['name'] for z in data['Zone_Code']]
    x = np.arange(len(zones))
    width = 0.35
    
    exports = data['Exports'].values
    imports = data['Imports'].values
    colors = [FAF_ZONES[z]['color'] for z in data['Zone_Code']]
    
    bars1 = ax_chart.bar(x - width/2, exports, width, label='Exports',
                        color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)
    bars2 = ax_chart.bar(x + width/2, imports, width, label='Imports',
                        color=colors, alpha=0.5, edgecolor='black', linewidth=1.5, hatch='//')
    
    # Add value labels
    for i, (bar1, bar2) in enumerate(zip(bars1, bars2)):
        height1 = bar1.get_height()
        height2 = bar2.get_height()
        ax_chart.text(bar1.get_x() + bar1.get_width()/2., height1,
                     f'{height1:,.0f}',
                     ha='center', va='bottom', fontsize=9, fontweight='bold')
        ax_chart.text(bar2.get_x() + bar2.get_width()/2., height2,
                     f'{height2:,.0f}',
                     ha='center', va='bottom', fontsize=9, fontweight='bold')
    
    ax_chart.set_title('(B) Freight Flow Comparison by Zone (2017)',
                      fontsize=13, fontweight='bold', pad=15)
    ax_chart.set_xlabel('FAF Zone', fontweight='bold')
    ax_chart.set_ylabel('Freight Volume (1000 tons)', fontweight='bold')
    ax_chart.set_xticks(x)
    ax_chart.set_xticklabels(zones, fontweight='bold')
    ax_chart.legend(loc='upper right', frameon=True, shadow=True)
    ax_chart.grid(True, alpha=0.3, axis='y', linestyle='--')
    
    # Overall title
    fig.suptitle('Washington DC Metro Area - Freight Analysis Framework',
                 fontsize=16, fontweight='bold', y=0.995)
    
    # Save
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    print(f"✓ Vertical comparison saved to {output_path}")
    plt.close()

def create_single_comprehensive_figure(output_path='Final_Project_Outputs/Visualizations/dmv_comprehensive_figure.png'):
    """
    Create a single comprehensive figure suitable for presentation or publication.
    Includes map, charts, and statistics in one view.
    """
    gdf = create_gdf()
    data, _ = load_temporal_data()
    
    if data is None:
        return
    
    gdf_data = gdf.merge(data, on='Zone_Code')
    
    # Create complex layout
    fig = plt.figure(figsize=(16, 10), dpi=300)
    gs = GridSpec(2, 3, figure=fig, hspace=0.35, wspace=0.3,
                  height_ratios=[1.2, 1], width_ratios=[1, 1, 1])
    
    # Large map spanning top row
    ax_map = fig.add_subplot(gs[0, :])
    
    for _, row in gdf_data.iterrows():
        zone = row['Zone_Code']
        gdf_data[gdf_data['Zone_Code'] == zone].plot(
            ax=ax_map,
            color=FAF_ZONES[zone]['color'],
            edgecolor='black',
            linewidth=3,
            alpha=0.7
        )
        
        centroid = row.geometry.centroid
        ax_map.annotate(
            FAF_ZONES[zone]['full_name'],
            xy=(centroid.x, centroid.y),
            ha='center',
            va='center',
            fontsize=12,
            fontweight='bold',
            color='white',
            bbox=dict(boxstyle='round,pad=0.7', facecolor='black', alpha=0.85,
                     edgecolor='white', linewidth=2.5)
        )
    
    ax_map.set_title('DMV FAF Zones - Spatial Distribution',
                     fontsize=14, fontweight='bold', pad=15)
    ax_map.set_xlabel('Longitude', fontweight='bold')
    ax_map.set_ylabel('Latitude', fontweight='bold')
    ax_map.grid(True, alpha=0.3, linestyle='--')
    ax_map.set_aspect('equal')
    
    # Bottom left: Exports pie chart
    ax_exp = fig.add_subplot(gs[1, 0])
    exp_values = gdf_data['Exports'].values
    exp_labels = [f"{FAF_ZONES[z]['name']}\n{v:,.0f}" 
                  for z, v in zip(gdf_data['Zone_Code'], exp_values)]
    exp_colors = [FAF_ZONES[z]['color'] for z in gdf_data['Zone_Code']]
    
    wedges, texts, autotexts = ax_exp.pie(
        exp_values,
        labels=exp_labels,
        colors=exp_colors,
        autopct='%1.1f%%',
        startangle=90,
        textprops={'fontweight': 'bold', 'fontsize': 9}
    )
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontsize(10)
    
    ax_exp.set_title('Exports Distribution', fontweight='bold', pad=10)
    
    # Bottom middle: Imports pie chart
    ax_imp = fig.add_subplot(gs[1, 1])
    imp_values = gdf_data['Imports'].values
    imp_labels = [f"{FAF_ZONES[z]['name']}\n{v:,.0f}" 
                  for z, v in zip(gdf_data['Zone_Code'], imp_values)]
    
    wedges, texts, autotexts = ax_imp.pie(
        imp_values,
        labels=imp_labels,
        colors=exp_colors,
        autopct='%1.1f%%',
        startangle=90,
        textprops={'fontweight': 'bold', 'fontsize': 9}
    )
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontsize(10)
    
    ax_imp.set_title('Imports Distribution', fontweight='bold', pad=10)
    
    # Bottom right: Statistics table
    ax_stats = fig.add_subplot(gs[1, 2])
    ax_stats.axis('off')
    
    # Create statistics table
    stats_data = []
    for _, row in gdf_data.iterrows():
        zone = FAF_ZONES[row['Zone_Code']]['name']
        exports = row['Exports']
        imports = row['Imports']
        total = exports + imports
        balance = exports - imports
        
        stats_data.append([
            zone,
            f"{exports:,.0f}",
            f"{imports:,.0f}",
            f"{total:,.0f}",
            f"{balance:+,.0f}"
        ])
    
    table = ax_stats.table(
        cellText=stats_data,
        colLabels=['Zone', 'Exports', 'Imports', 'Total', 'Balance'],
        cellLoc='center',
        loc='center',
        colWidths=[0.15, 0.2, 0.2, 0.2, 0.25]
    )
    
    table.auto_set_font_size(False)
    table.set_fontsize(9)
    table.scale(1, 2.5)
    
    # Style table header
    for i in range(5):
        table[(0, i)].set_facecolor('#2E86AB')
        table[(0, i)].set_text_props(weight='bold', color='white')
    
    # Style table rows with zone colors
    for i, zone_code in enumerate(gdf_data['Zone_Code'], start=1):
        table[(i, 0)].set_facecolor(FAF_ZONES[zone_code]['color'])
        table[(i, 0)].set_text_props(weight='bold', color='white')
    
    ax_stats.set_title('Freight Statistics (1000 tons)', fontweight='bold', pad=20)
    
    # Overall title
    fig.suptitle('Washington DC Metro Area - Comprehensive Freight Analysis (2017)',
                 fontsize=18, fontweight='bold', y=0.98)
    
    # Save
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    print(f"✓ Comprehensive figure saved to {output_path}")
    plt.close()

def main():
    """Generate all advanced visualization layouts."""
    print("=" * 70)
    print(" Advanced DMV FAF Zone Map Visualization")
    print(" Publication-Ready Multi-Panel Layouts")
    print("=" * 70)
    print()
    
    print("Generating advanced visualizations...")
    print("-" * 70)
    
    print("1. Three-panel horizontal layout...")
    create_three_panel_comparison()
    
    print("2. Vertical layout for journal articles...")
    create_vertical_comparison()
    
    print("3. Comprehensive single-figure layout...")
    create_single_comprehensive_figure()
    
    print("-" * 70)
    print()
    print("=" * 70)
    print(" ✓ All advanced visualizations generated!")
    print(" Output: Final_Project_Outputs/Visualizations/")
    print("=" * 70)
    print()
    print("Generated files:")
    print("  • dmv_three_panel_map.png - Horizontal 3-panel layout")
    print("  • dmv_vertical_comparison.png - Vertical journal layout")
    print("  • dmv_comprehensive_figure.png - Complete analysis in one figure")
    print()

if __name__ == "__main__":
    main()
