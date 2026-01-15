"""
FAF Data Visualization - Create comprehensive visual representations
This script generates various charts and graphs to visualize freight flows,
trade patterns, and regional dependencies in the DC-VA-MD metro area.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 11
plt.rcParams['font.weight'] = 'bold'
plt.rcParams['axes.labelweight'] = 'bold'
plt.rcParams['axes.labelsize'] = 13
plt.rcParams['xtick.labelsize'] = 12
plt.rcParams['ytick.labelsize'] = 12

# Define file paths
data_dir = os.path.dirname(os.path.abspath(__file__))
exports_file = os.path.join(data_dir, 'faf_selected_subset_Exports.csv')
imports_file = os.path.join(data_dir, 'faf_selected_subset_Imports.csv')
intraregional_file = os.path.join(data_dir, 'faf_selected_subset_IntraRegional.csv')
analysis_file = os.path.join(data_dir, 'FAF_Zone_Analysis.xlsx')

# Create output directory for visualizations
viz_dir = os.path.join(data_dir, 'visualizations')
os.makedirs(viz_dir, exist_ok=True)

# Read the data files
print("Reading data files...")
exports_df = pd.read_csv(exports_file)
imports_df = pd.read_csv(imports_file)
intraregional_df = pd.read_csv(intraregional_file)
analysis_df = pd.read_excel(analysis_file)

# Clean zone names for all dataframes
def clean_zone_name(zone_name):
    if 'DC Part' in str(zone_name):
        return 'DC'
    elif 'MD Part' in str(zone_name):
        return 'MD'
    elif 'VA Part' in str(zone_name):
        return 'VA'
    return zone_name

exports_df['Zone'] = exports_df['dms_orig'].apply(clean_zone_name)
imports_df['Zone'] = imports_df['dms_dest'].apply(clean_zone_name)
intraregional_df['Origin'] = intraregional_df['dms_orig'].apply(clean_zone_name)
intraregional_df['Destination'] = intraregional_df['dms_dest'].apply(clean_zone_name)

# Clean commodity names
def clean_commodity_name(commodity):
    return commodity.split('-')[1] if '-' in commodity else commodity

exports_df['Commodity'] = exports_df['sctg2'].apply(clean_commodity_name)
imports_df['Commodity'] = imports_df['sctg2'].apply(clean_commodity_name)
intraregional_df['Commodity'] = intraregional_df['sctg2'].apply(clean_commodity_name)

print("Generating visualizations...\n")

# ========== VISUALIZATION 1: Imports vs Exports vs Consumption by Zone ==========
print("1. Creating Imports vs Exports vs Consumption comparison...")
fig, ax = plt.subplots(figsize=(14, 7))

zones = analysis_df['FAF Zone'].str.extract(r'(DC|MD|VA)')[0].tolist()
imports = analysis_df['Imports'].tolist()
exports = analysis_df['Exports'].tolist()
consumption = analysis_df['Consumption'].tolist()

x = np.arange(len(zones))
width = 0.25

bars1 = ax.bar(x - width, imports, width, label='Imports', color='#E74C3C', alpha=0.8)
bars2 = ax.bar(x, exports, width, label='Exports', color='#3498DB', alpha=0.8)
bars3 = ax.bar(x + width, consumption, width, label='Consumption', color='#9B59B6', alpha=0.8)

ax.set_xlabel('FAF Zone', fontsize=12, fontweight='bold')
ax.set_ylabel('Thousand Tons (2017)', fontsize=12, fontweight='bold')
ax.set_title('International Trade Flows and Consumption by Zone\nImports vs Exports vs Consumption', fontsize=14, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(zones)
ax.legend(fontsize=11, loc='upper left')
ax.grid(axis='y', alpha=0.3)

# Add value labels on bars
for bars in [bars1, bars2, bars3]:
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}',
                ha='center', va='bottom', fontsize=9)

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '01_imports_vs_exports.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 01_imports_vs_exports.png")
plt.close()

# ========== VISUALIZATION 2: Self-Reliance Analysis ==========
print("2. Creating Self-Reliance analysis...")
fig, ax = plt.subplots(figsize=(10, 7))

colors = ['#E74C3C', '#F39C12', '#27AE60']
bars = ax.bar(zones, analysis_df['Self Reliance (%)'], color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)

ax.set_xlabel('FAF Zone', fontsize=12, fontweight='bold')
ax.set_ylabel('Self-Reliance (%)', fontsize=12, fontweight='bold')
ax.set_title('Regional Self-Reliance in Agricultural Production\n(Self-Loop / Total Consumption)', 
             fontsize=14, fontweight='bold', pad=20)
ax.set_ylim(0, 100)
ax.axhline(y=50, color='gray', linestyle='--', linewidth=1, alpha=0.5, label='50% threshold')
ax.legend()

# Add value labels
for i, bar in enumerate(bars):
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height,
            f'{height:.1f}%',
            ha='center', va='bottom', fontsize=11, fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '02_self_reliance.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 02_self_reliance.png")
plt.close()

# ========== VISUALIZATION 3: Consumption Breakdown ==========
print("3. Creating consumption breakdown...")
fig, ax = plt.subplots(figsize=(12, 7))

self_loop = analysis_df['Self Loop'].tolist()
imports = analysis_df['Imports'].tolist()

x = np.arange(len(zones))
width = 0.6

bars1 = ax.bar(x, self_loop, width, label='Self-Loop (Local Production)', color='#27AE60', alpha=0.8)
bars2 = ax.bar(x, imports, width, bottom=self_loop, label='Imports (External)', color='#3498DB', alpha=0.8)

ax.set_xlabel('FAF Zone', fontsize=12, fontweight='bold')
ax.set_ylabel('Thousand Tons (2017)', fontsize=12, fontweight='bold')
ax.set_title('Consumption Sources by Zone\nLocal Production vs External Imports', 
             fontsize=14, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(zones)
ax.legend(fontsize=11, loc='upper left')

# Add total consumption labels
for i, zone in enumerate(zones):
    total = self_loop[i] + imports[i]
    ax.text(i, total, f'{total:.1f}', ha='center', va='bottom', fontsize=10, fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '03_consumption_breakdown.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 03_consumption_breakdown.png")
plt.close()

# ========== VISUALIZATION 4: Export Commodity Breakdown ==========
print("4. Creating export commodity breakdown...")
fig, axes = plt.subplots(1, 3, figsize=(16, 6))

for idx, zone in enumerate(['DC', 'MD', 'VA']):
    zone_exports = exports_df[exports_df['Zone'] == zone].copy()
    zone_exports = zone_exports.sort_values('thousand tons in 2017', ascending=True)
    
    axes[idx].barh(zone_exports['Commodity'], zone_exports['thousand tons in 2017'], 
                   color=colors[idx], alpha=0.8, edgecolor='black', linewidth=0.5)
    axes[idx].set_xlabel('Thousand Tons', fontsize=10, fontweight='bold')
    axes[idx].set_title(f'{zone} Exports by Commodity', fontsize=11, fontweight='bold')
    axes[idx].grid(axis='x', alpha=0.3)
    
    # Add value labels
    for i, v in enumerate(zone_exports['thousand tons in 2017']):
        axes[idx].text(v, i, f' {v:.1f}', va='center', fontsize=8)

plt.suptitle('Export Composition by Commodity Type (2017)', fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '04_export_by_commodity.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 04_export_by_commodity.png")
plt.close()

# ========== VISUALIZATION 5: Import Commodity Breakdown ==========
print("5. Creating import commodity breakdown...")
fig, axes = plt.subplots(1, 3, figsize=(16, 6))

for idx, zone in enumerate(['DC', 'MD', 'VA']):
    zone_imports = imports_df[imports_df['Zone'] == zone].copy()
    zone_imports = zone_imports.sort_values('thousand tons in 2017', ascending=True)
    
    axes[idx].barh(zone_imports['Commodity'], zone_imports['thousand tons in 2017'], 
                   color=colors[idx], alpha=0.8, edgecolor='black', linewidth=0.5)
    axes[idx].set_xlabel('Thousand Tons', fontsize=10, fontweight='bold')
    axes[idx].set_title(f'{zone} Imports by Commodity', fontsize=11, fontweight='bold')
    axes[idx].grid(axis='x', alpha=0.3)
    
    # Add value labels
    for i, v in enumerate(zone_imports['thousand tons in 2017']):
        axes[idx].text(v, i, f' {v:.1f}', va='center', fontsize=8)

plt.suptitle('Import Composition by Commodity Type (2017)', fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '05_import_by_commodity.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 05_import_by_commodity.png")
plt.close()

# ========== VISUALIZATION 6: Intraregional Flow Matrix ==========
print("6. Creating intraregional flow matrix (heatmap)...")

# Create flow matrix
flow_matrix = intraregional_df.groupby(['Origin', 'Destination'])['thousand tons in 2017'].sum().reset_index()
flow_pivot = flow_matrix.pivot(index='Origin', columns='Destination', values='thousand tons in 2017').fillna(0)

# Ensure all zones are present
all_zones = ['DC', 'MD', 'VA']
for zone in all_zones:
    if zone not in flow_pivot.index:
        flow_pivot.loc[zone] = 0
    if zone not in flow_pivot.columns:
        flow_pivot[zone] = 0

flow_pivot = flow_pivot.loc[all_zones, all_zones]

fig, ax = plt.subplots(figsize=(10, 8))
sns.heatmap(flow_pivot, annot=True, fmt='.1f', cmap='YlOrRd', cbar_kws={'label': 'Thousand Tons'},
            linewidths=1, linecolor='white', square=True, ax=ax)
ax.set_title('Intraregional Freight Flow Matrix (2017)\nTotal Agricultural Commodity Flows', 
             fontsize=14, fontweight='bold', pad=20)
ax.set_xlabel('Destination Zone', fontsize=12, fontweight='bold')
ax.set_ylabel('Origin Zone', fontsize=12, fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '06_flow_matrix_heatmap.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 06_flow_matrix_heatmap.png")
plt.close()

# ========== VISUALIZATION 7: Trade Balance ==========
print("7. Creating trade balance analysis...")
fig, ax = plt.subplots(figsize=(12, 7))

trade_balance = analysis_df['Exports'].values - analysis_df['Imports'].values
colors_balance = ['#E74C3C' if x < 0 else '#27AE60' for x in trade_balance]

bars = ax.bar(zones, trade_balance, color=colors_balance, alpha=0.8, edgecolor='black', linewidth=1.5)
ax.axhline(y=0, color='black', linewidth=2)

ax.set_xlabel('FAF Zone', fontsize=12, fontweight='bold')
ax.set_ylabel('Trade Balance (Thousand Tons)', fontsize=12, fontweight='bold')
ax.set_title('International Trade Balance by Zone (2017)\nExports minus Imports', 
             fontsize=14, fontweight='bold', pad=20)
ax.grid(axis='y', alpha=0.3)

# Add value labels
for i, bar in enumerate(bars):
    height = bar.get_height()
    label_pos = height + (50 if height > 0 else -50)
    ax.text(bar.get_x() + bar.get_width()/2., label_pos,
            f'{height:.1f}',
            ha='center', va='bottom' if height > 0 else 'top', 
            fontsize=11, fontweight='bold')

# Add legend
from matplotlib.patches import Patch
legend_elements = [Patch(facecolor='#27AE60', alpha=0.8, label='Trade Surplus (Net Exporter)'),
                   Patch(facecolor='#E74C3C', alpha=0.8, label='Trade Deficit (Net Importer)')]
ax.legend(handles=legend_elements, fontsize=11)

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '07_trade_balance.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 07_trade_balance.png")
plt.close()

# ========== VISUALIZATION 8: Comprehensive Overview Dashboard ==========
print("8. Creating comprehensive dashboard...")
fig = plt.figure(figsize=(18, 12))
gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)

# Plot 1: Trade flows
ax1 = fig.add_subplot(gs[0, :2])
x_pos = np.arange(len(zones))
width = 0.35
ax1.bar(x_pos - width/2, analysis_df['Imports'], width, label='Imports', color='#E74C3C', alpha=0.8)
ax1.bar(x_pos + width/2, analysis_df['Exports'], width, label='Exports', color='#3498DB', alpha=0.8)
ax1.set_ylabel('Thousand Tons', fontweight='bold')
ax1.set_title('International Trade Flows', fontweight='bold')
ax1.set_xticks(x_pos)
ax1.set_xticklabels(zones)
ax1.legend()
ax1.grid(axis='y', alpha=0.3)

# Plot 2: Self-Reliance pie chart
ax2 = fig.add_subplot(gs[0, 2])
avg_self_reliance = analysis_df['Self Reliance (%)'].mean()
colors_pie = ['#27AE60', '#E74C3C']
ax2.pie([avg_self_reliance, 100-avg_self_reliance], 
        labels=['Self-Reliant', 'Import-Dependent'],
        autopct='%1.1f%%', startangle=90, colors=colors_pie, textprops={'fontsize': 10})
ax2.set_title('Regional Avg\nSelf-Reliance', fontweight='bold')

# Plot 3: Consumption breakdown
ax3 = fig.add_subplot(gs[1, :2])
bottom = np.zeros(len(zones))
ax3.bar(zones, analysis_df['Self Loop'], label='Local Production', color='#27AE60', alpha=0.8)
ax3.bar(zones, analysis_df['Imports'], bottom=analysis_df['Self Loop'], 
        label='Imports', color='#3498DB', alpha=0.8)
ax3.set_ylabel('Thousand Tons', fontweight='bold')
ax3.set_title('Consumption Sources', fontweight='bold')
ax3.legend()
ax3.grid(axis='y', alpha=0.3)

# Plot 4: Top commodities by total flow
ax4 = fig.add_subplot(gs[1, 2])
commodity_totals = pd.concat([
    exports_df[['Commodity', 'thousand tons in 2017']],
    imports_df[['Commodity', 'thousand tons in 2017']]
]).groupby('Commodity').sum().sort_values('thousand tons in 2017', ascending=True)
ax4.barh(commodity_totals.index, commodity_totals['thousand tons in 2017'], 
         color='#9B59B6', alpha=0.8)
ax4.set_xlabel('Thousand Tons', fontsize=9, fontweight='bold')
ax4.set_title('Total Trade by\nCommodity', fontweight='bold', fontsize=10)
ax4.tick_params(labelsize=8)

# Plot 5: Flow matrix
ax5 = fig.add_subplot(gs[2, :])
sns.heatmap(flow_pivot, annot=True, fmt='.0f', cmap='YlOrRd', 
            linewidths=1, linecolor='white', square=True, ax=ax5,
            cbar_kws={'label': 'Thousand Tons', 'shrink': 0.8})
ax5.set_title('Intraregional Flow Matrix', fontweight='bold')
ax5.set_xlabel('Destination', fontweight='bold')
ax5.set_ylabel('Origin', fontweight='bold')

fig.suptitle('FAF Data Comprehensive Dashboard - Washington DC-VA-MD Metro Area (2017)', 
             fontsize=16, fontweight='bold', y=0.995)

plt.savefig(os.path.join(viz_dir, '08_comprehensive_dashboard.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 08_comprehensive_dashboard.png")
plt.close()

# ========== VISUALIZATION 9: Network Diagram of Flows ==========
print("9. Creating network flow diagram...")
fig, ax = plt.subplots(figsize=(14, 10))

# Filter inter-regional flows (exclude self-loops)
inter_flows = intraregional_df[intraregional_df['Origin'] != intraregional_df['Destination']].copy()
flow_totals = inter_flows.groupby(['Origin', 'Destination'])['thousand tons in 2017'].sum().reset_index()

# Position zones in a triangle
positions = {
    'DC': (0.5, 1.0),
    'MD': (0.2, 0.2),
    'VA': (0.8, 0.2)
}

# Draw zones as circles
for zone, (x, y) in positions.items():
    circle = plt.Circle((x, y), 0.08, color=colors[['DC', 'MD', 'VA'].index(zone)], 
                        alpha=0.7, linewidth=3, edgecolor='black')
    ax.add_patch(circle)
    ax.text(x, y, zone, ha='center', va='center', fontsize=20, fontweight='bold', color='white')

# Draw flows as arrows
for _, row in flow_totals.iterrows():
    orig = row['Origin']
    dest = row['Destination']
    volume = row['thousand tons in 2017']
    
    x1, y1 = positions[orig]
    x2, y2 = positions[dest]
    
    # Offset for curved arrows
    dx = x2 - x1
    dy = y2 - y1
    
    # Arrow properties based on volume
    arrow_width = max(0.002, volume / 150)  # Scale arrow width by volume
    
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle='->', lw=arrow_width*10, 
                              color='gray', alpha=0.6,
                              connectionstyle='arc3,rad=0.2'))
    
    # Add flow labels
    mid_x = (x1 + x2) / 2
    mid_y = (y1 + y2) / 2
    offset = 0.05
    if orig == 'MD' and dest == 'DC':
        mid_y += offset
    elif orig == 'VA' and dest == 'DC':
        mid_y += offset
    elif orig == 'MD' and dest == 'VA':
        mid_x -= offset
    elif orig == 'VA' and dest == 'MD':
        mid_x += offset
        
    ax.text(mid_x, mid_y, f'{volume:.0f}', ha='center', va='center',
            fontsize=10, fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='gray', alpha=0.8))

ax.set_xlim(0, 1)
ax.set_ylim(0, 1.2)
ax.set_aspect('equal')
ax.axis('off')
ax.set_title('Intraregional Agricultural Freight Flow Network (2017)\nArrow width represents flow volume', 
             fontsize=14, fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '09_network_flow_diagram.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 09_network_flow_diagram.png")
plt.close()

print("\n" + "="*80)
print("All visualizations generated successfully!")
print(f"Location: {viz_dir}")
print("="*80)
print("\nGenerated files:")
print("  1. 01_imports_vs_exports.png - Trade flow comparison")
print("  2. 02_self_reliance.png - Regional self-sufficiency")
print("  3. 03_consumption_breakdown.png - Local vs external sources")
print("  4. 04_export_by_commodity.png - Export composition")
print("  5. 05_import_by_commodity.png - Import composition")
print("  6. 06_flow_matrix_heatmap.png - Intraregional flows")
print("  7. 07_trade_balance.png - Net trade position")
print("  8. 08_comprehensive_dashboard.png - Complete overview")
print("  9. 09_network_flow_diagram.png - Visual flow network")
print("="*80)
