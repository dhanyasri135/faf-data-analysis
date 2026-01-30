"""
Complete FAF Data Visualization Suite
Generates all comprehensive visualizations for freight flows, trade patterns, 
and regional dependencies in the DC-VA-MD metro area (2017-2022)
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os
from matplotlib.gridspec import GridSpec
from matplotlib.patches import Rectangle, FancyBboxPatch

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 10)
plt.rcParams['font.size'] = 11
plt.rcParams['font.weight'] = 'bold'
plt.rcParams['axes.labelweight'] = 'bold'
plt.rcParams['axes.labelsize'] = 13
plt.rcParams['xtick.labelsize'] = 12
plt.rcParams['ytick.labelsize'] = 12

# Define file paths
data_dir = os.path.dirname(os.path.abspath(__file__))
raw_data_dir = os.path.join(data_dir, 'Raw_Data')

# Data files
exports_file = os.path.join(raw_data_dir, 'faf_selected_subset_Exports.csv')
imports_file = os.path.join(raw_data_dir, 'faf_selected_subset_Imports.csv')
intraregional_file = os.path.join(raw_data_dir, 'faf_selected_subset_IntraRegional.csv')
exports_temporal_file = os.path.join(raw_data_dir, 'faf_selected_subset_ExportFlows_2017 adn 2022.csv')
imports_temporal_file = os.path.join(raw_data_dir, 'faf_selected_subset_Import Flows_2017 and 2022.csv')
analysis_file = os.path.join(raw_data_dir, 'FAF_Zone_Analysis.xlsx')
analysis_temporal_file = os.path.join(raw_data_dir, 'FAF_Zone_Analysis_2017_2022.xlsx')

# Create output directory
viz_dir = os.path.join(data_dir, 'Final_Project_Outputs', 'Visualizations')
os.makedirs(viz_dir, exist_ok=True)

print("=" * 80)
print("FAF DATA VISUALIZATION SUITE - GENERATING ALL VISUALIZATIONS")
print("=" * 80)

# Helper functions
def clean_zone_name(zone_name):
    """Clean zone names to simple DC/MD/VA format"""
    if 'DC Part' in str(zone_name):
        return 'DC'
    elif 'MD Part' in str(zone_name):
        return 'MD'
    elif 'VA Part' in str(zone_name):
        return 'VA'
    return zone_name

def clean_commodity_name(commodity):
    """Extract commodity name from SCTG code"""
    return commodity.split('-')[1] if '-' in commodity else commodity

# Read all data files
print("\nReading data files...")
try:
    exports_df = pd.read_csv(exports_file)
    imports_df = pd.read_csv(imports_file)
    intraregional_df = pd.read_csv(intraregional_file)
    analysis_df = pd.read_excel(analysis_file)
    
    # Temporal data
    exports_temporal_df = pd.read_csv(exports_temporal_file)
    imports_temporal_df = pd.read_csv(imports_temporal_file)
    analysis_temporal_df = pd.read_excel(analysis_temporal_file)
    
    print("✓ All data files loaded successfully")
except Exception as e:
    print(f"Error loading data: {e}")
    exit(1)

# Clean data
exports_df['Zone'] = exports_df['dms_orig'].apply(clean_zone_name)
imports_df['Zone'] = imports_df['dms_dest'].apply(clean_zone_name)
intraregional_df['Origin'] = intraregional_df['dms_orig'].apply(clean_zone_name)
intraregional_df['Destination'] = intraregional_df['dms_dest'].apply(clean_zone_name)

exports_df['Commodity'] = exports_df['sctg2'].apply(clean_commodity_name)
imports_df['Commodity'] = imports_df['sctg2'].apply(clean_commodity_name)
intraregional_df['Commodity'] = intraregional_df['sctg2'].apply(clean_commodity_name)

exports_temporal_df['Zone'] = exports_temporal_df['dms_orig'].apply(clean_zone_name)
imports_temporal_df['Zone'] = imports_temporal_df['dms_dest'].apply(clean_zone_name)
exports_temporal_df['Commodity'] = exports_temporal_df['sctg2'].apply(clean_commodity_name)
imports_temporal_df['Commodity'] = imports_temporal_df['sctg2'].apply(clean_commodity_name)

analysis_temporal_df['Zone'] = analysis_temporal_df['FAF Zone'].apply(clean_zone_name)

zones = ['DC', 'MD', 'VA']
colors_zone = {'DC': '#E74C3C', 'MD': '#F39C12', 'VA': '#27AE60'}

print("\n" + "=" * 80)
print("GENERATING VISUALIZATIONS")
print("=" * 80 + "\n")

# ============================================================================
# VISUALIZATION 1: Imports vs Exports vs Consumption (2017 Data)
# ============================================================================
print("1. Creating Imports vs Exports vs Consumption comparison (2017)...")
fig, ax = plt.subplots(figsize=(14, 7))

zones_list = analysis_df['FAF Zone'].str.extract(r'(DC|MD|VA)')[0].tolist()
imports = analysis_df['Imports'].tolist()
exports = analysis_df['Exports'].tolist()
consumption = analysis_df['Consumption'].tolist()

x = np.arange(len(zones_list))
width = 0.25

bars1 = ax.bar(x - width, imports, width, label='Imports', color='#E74C3C', alpha=0.8)
bars2 = ax.bar(x, exports, width, label='Exports', color='#3498DB', alpha=0.8)
bars3 = ax.bar(x + width, consumption, width, label='Consumption', color='#9B59B6', alpha=0.8)

ax.set_xlabel('FAF Zone', fontsize=12, fontweight='bold')
ax.set_ylabel('Thousand Tons (2017)', fontsize=12, fontweight='bold')
ax.set_title('International Trade Flows and Consumption by Zone (2017)\nImports vs Exports vs Consumption', 
             fontsize=14, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(zones_list)
ax.legend(fontsize=11, loc='upper left')
ax.grid(axis='y', alpha=0.3)

for bars in [bars1, bars2, bars3]:
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}', ha='center', va='bottom', fontsize=9)

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '01_imports_vs_exports_2017.png'), dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Saved: 01_imports_vs_exports_2017.png")

# ============================================================================
# VISUALIZATION 2: Self-Reliance Analysis
# ============================================================================
print("2. Creating Self-Reliance analysis...")
fig, ax = plt.subplots(figsize=(12, 7))

zones_list = analysis_df['FAF Zone'].str.extract(r'(DC|MD|VA)')[0].tolist()
self_reliance = analysis_df['Self Reliance (%)'].tolist()
colors = ['#E74C3C', '#F39C12', '#27AE60']

bars = ax.bar(zones_list, self_reliance, color=colors, alpha=0.8, edgecolor='black', linewidth=2)

ax.set_ylabel('Self-Reliance (%)', fontsize=12, fontweight='bold')
ax.set_xlabel('FAF Zone', fontsize=12, fontweight='bold')
ax.set_title('Regional Self-Reliance: Intra-Regional Supply as % of Total Consumption', 
             fontsize=14, fontweight='bold', pad=20)
ax.axhline(y=50, color='red', linestyle='--', linewidth=2, label='50% Threshold', alpha=0.7)
ax.legend(fontsize=11)
ax.grid(axis='y', alpha=0.3)

for bar in bars:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height,
            f'{height:.1f}%', ha='center', va='bottom', fontsize=12, fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '02_self_reliance.png'), dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Saved: 02_self_reliance.png")

# ============================================================================
# VISUALIZATION 3: Consumption Breakdown (Stacked Bar)
# ============================================================================
print("3. Creating consumption breakdown...")
fig, ax = plt.subplots(figsize=(12, 7))

zones_list = analysis_df['FAF Zone'].str.extract(r'(DC|MD|VA)')[0].tolist()
intra_regional = analysis_df['Intra-Regional'].tolist()
imports = analysis_df['Imports'].tolist()

x = np.arange(len(zones_list))
p1 = ax.bar(x, intra_regional, label='Intra-Regional (Local)', color='#27AE60', alpha=0.8)
p2 = ax.bar(x, imports, bottom=intra_regional, label='Imports (External)', color='#E74C3C', alpha=0.8)

ax.set_ylabel('Thousand Tons', fontsize=12, fontweight='bold')
ax.set_xlabel('FAF Zone', fontsize=12, fontweight='bold')
ax.set_title('Consumption Breakdown: Local vs External Sources', fontsize=14, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(zones_list)
ax.legend(fontsize=11, loc='upper left')
ax.grid(axis='y', alpha=0.3)

for i, (p_1, p_2) in enumerate(zip(p1, p2)):
    ax.text(p_1.get_x() + p_1.get_width()/2., p_1.get_height()/2,
            f'{intra_regional[i]:.0f}', ha='center', va='center', fontsize=10, fontweight='bold', color='white')
    ax.text(p_2.get_x() + p_2.get_width()/2., intra_regional[i] + p_2.get_height()/2,
            f'{imports[i]:.0f}', ha='center', va='center', fontsize=10, fontweight='bold', color='white')

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '03_consumption_breakdown.png'), dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Saved: 03_consumption_breakdown.png")

# ============================================================================
# VISUALIZATION 4: Export by Commodity (Top 10)
# ============================================================================
print("4. Creating export commodity breakdown...")
top_export_commodities = exports_df.groupby('Commodity')['value'].sum().nlargest(10).reset_index()

fig, ax = plt.subplots(figsize=(12, 8))
bars = ax.barh(top_export_commodities['Commodity'], top_export_commodities['value'], 
               color='#3498DB', alpha=0.8, edgecolor='black', linewidth=1.5)

ax.set_xlabel('Export Value (Thousand Tons)', fontsize=12, fontweight='bold')
ax.set_title('Top 10 Export Commodities from DMV Region', fontsize=14, fontweight='bold', pad=20)
ax.grid(axis='x', alpha=0.3)

for i, bar in enumerate(bars):
    width = bar.get_width()
    ax.text(width, bar.get_y() + bar.get_height()/2., 
            f' {width:.0f}', ha='left', va='center', fontsize=10)

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '04_export_by_commodity.png'), dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Saved: 04_export_by_commodity.png")

# ============================================================================
# VISUALIZATION 5: Import by Commodity (Top 10)
# ============================================================================
print("5. Creating import commodity breakdown...")
top_import_commodities = imports_df.groupby('Commodity')['value'].sum().nlargest(10).reset_index()

fig, ax = plt.subplots(figsize=(12, 8))
bars = ax.barh(top_import_commodities['Commodity'], top_import_commodities['value'], 
               color='#E74C3C', alpha=0.8, edgecolor='black', linewidth=1.5)

ax.set_xlabel('Import Value (Thousand Tons)', fontsize=12, fontweight='bold')
ax.set_title('Top 10 Import Commodities to DMV Region', fontsize=14, fontweight='bold', pad=20)
ax.grid(axis='x', alpha=0.3)

for i, bar in enumerate(bars):
    width = bar.get_width()
    ax.text(width, bar.get_y() + bar.get_height()/2., 
            f' {width:.0f}', ha='left', va='center', fontsize=10)

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '05_import_by_commodity.png'), dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Saved: 05_import_by_commodity.png")

# ============================================================================
# VISUALIZATION 6: Intraregional Flow Matrix Heatmap
# ============================================================================
print("6. Creating intraregional flow matrix (heatmap)...")
flow_matrix = intraregional_df.groupby(['Origin', 'Destination'])['value'].sum().unstack(fill_value=0)
flow_matrix = flow_matrix.reindex(index=zones, columns=zones, fill_value=0)

fig, ax = plt.subplots(figsize=(10, 8))
sns.heatmap(flow_matrix, annot=True, fmt='.0f', cmap='YlOrRd', 
            linewidths=2, linecolor='black', cbar_kws={'label': 'Thousand Tons'}, ax=ax)

ax.set_xlabel('Destination Zone', fontsize=12, fontweight='bold')
ax.set_ylabel('Origin Zone', fontsize=12, fontweight='bold')
ax.set_title('Intra-Regional Freight Flow Matrix\n(Within DMV Region)', fontsize=14, fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '06_flow_matrix_heatmap.png'), dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Saved: 06_flow_matrix_heatmap.png")

# ============================================================================
# VISUALIZATION 7: Temporal Comparison (2017 vs 2022)
# ============================================================================
print("7. Creating temporal comparison (2017 vs 2022)...")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 7))

x = np.arange(len(zones))
width = 0.25

# 2017 data
imports_2017 = [analysis_temporal_df[analysis_temporal_df['Zone'] == z]['Imports 2017'].values[0] for z in zones]
exports_2017 = [analysis_temporal_df[analysis_temporal_df['Zone'] == z]['Exports 2017'].values[0] for z in zones]
consumption_2017 = [analysis_temporal_df[analysis_temporal_df['Zone'] == z]['Consumption 2017'].values[0] for z in zones]

bars1_1 = ax1.bar(x - width, imports_2017, width, label='Imports', color='#E74C3C', alpha=0.8)
bars1_2 = ax1.bar(x, exports_2017, width, label='Exports', color='#3498DB', alpha=0.8)
bars1_3 = ax1.bar(x + width, consumption_2017, width, label='Consumption', color='#9B59B6', alpha=0.8)

ax1.set_xlabel('FAF Zone', fontsize=12, fontweight='bold')
ax1.set_ylabel('Thousand Tons', fontsize=12, fontweight='bold')
ax1.set_title('2017 Trade Flows', fontsize=14, fontweight='bold')
ax1.set_xticks(x)
ax1.set_xticklabels(zones)
ax1.legend(fontsize=11, loc='upper left')
ax1.grid(axis='y', alpha=0.3)

for bars in [bars1_1, bars1_2, bars1_3]:
    for bar in bars:
        height = bar.get_height()
        if height > 0:
            ax1.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.0f}', ha='center', va='bottom', fontsize=9)

# 2022 data
imports_2022 = [analysis_temporal_df[analysis_temporal_df['Zone'] == z]['Imports 2022'].values[0] for z in zones]
exports_2022 = [analysis_temporal_df[analysis_temporal_df['Zone'] == z]['Exports 2022'].values[0] for z in zones]
consumption_2022 = [analysis_temporal_df[analysis_temporal_df['Zone'] == z]['Consumption 2022'].values[0] for z in zones]

bars2_1 = ax2.bar(x - width, imports_2022, width, label='Imports', color='#E74C3C', alpha=0.8)
bars2_2 = ax2.bar(x, exports_2022, width, label='Exports', color='#3498DB', alpha=0.8)
bars2_3 = ax2.bar(x + width, consumption_2022, width, label='Consumption', color='#9B59B6', alpha=0.8)

ax2.set_xlabel('FAF Zone', fontsize=12, fontweight='bold')
ax2.set_ylabel('Thousand Tons', fontsize=12, fontweight='bold')
ax2.set_title('2022 Trade Flows', fontsize=14, fontweight='bold')
ax2.set_xticks(x)
ax2.set_xticklabels(zones)
ax2.legend(fontsize=11, loc='upper left')
ax2.grid(axis='y', alpha=0.3)

for bars in [bars2_1, bars2_2, bars2_3]:
    for bar in bars:
        height = bar.get_height()
        if height > 0:
            ax2.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.0f}', ha='center', va='bottom', fontsize=9)

plt.suptitle('Temporal Comparison: 2017 vs 2022 Trade Flows', fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '07_temporal_comparison_2017_2022.png'), dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Saved: 07_temporal_comparison_2017_2022.png")

# ============================================================================
# VISUALIZATION 8: Self-Reliance Bubble Chart (2017 → 2022)
# ============================================================================
print("8. Creating self-reliance bubble chart (temporal)...")
fig, ax = plt.subplots(figsize=(14, 10))

colors = ['#e74c3c', '#3498db', '#2ecc71']

for idx, (_, row) in enumerate(analysis_temporal_df.iterrows()):
    # 2017 bubble
    ax.scatter(row['Self Reliance 2017 (%)'], row['Consumption 2017'], 
              s=row['Consumption 2017']*2, alpha=0.6, color=colors[idx],
              edgecolors='black', linewidth=2, label=f"{row['Zone']} 2017")
    
    # 2022 bubble
    ax.scatter(row['Self Reliance 2022 (%)'], row['Consumption 2022'], 
              s=row['Consumption 2022']*2, alpha=0.9, color=colors[idx],
              edgecolors='black', linewidth=3, marker='D', label=f"{row['Zone']} 2022")
    
    # Arrow showing transition
    ax.annotate('', xy=(row['Self Reliance 2022 (%)'], row['Consumption 2022']),
               xytext=(row['Self Reliance 2017 (%)'], row['Consumption 2017']),
               arrowprops=dict(arrowstyle='->', lw=2, color=colors[idx], alpha=0.7))
    
    # Zone labels
    ax.text(row['Self Reliance 2017 (%)'], row['Consumption 2017'], 
           f"  {row['Zone']}", fontsize=12, fontweight='bold', va='center')

ax.set_xlabel('Self-Reliance (%)', fontsize=15, fontweight='bold')
ax.set_ylabel('Total Consumption (thousand tons)', fontsize=15, fontweight='bold')
ax.set_title('Regional Self-Reliance vs Consumption Dynamics (2017→2022)\nBubble Size = Consumption Volume | Circles=2017, Diamonds=2022', 
            fontsize=16, fontweight='bold', pad=20)
ax.grid(True, alpha=0.3)
ax.legend(loc='upper right', fontsize=10, ncol=2)

ax.axvline(x=50, color='gray', linestyle='--', alpha=0.5)
ax.text(50, ax.get_ylim()[1]*0.95, 'Import Dependent ←  → Self-Reliant', 
       ha='center', fontsize=11, style='italic', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '08_self_reliance_bubble_chart.png'), dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Saved: 08_self_reliance_bubble_chart.png")

# ============================================================================
# VISUALIZATION 9: Trade Balance Analysis
# ============================================================================
print("9. Creating trade balance analysis...")
analysis_temporal_df['Trade Balance 2017'] = analysis_temporal_df['Exports 2017'] - analysis_temporal_df['Imports 2017']
analysis_temporal_df['Trade Balance 2022'] = analysis_temporal_df['Exports 2022'] - analysis_temporal_df['Imports 2022']

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# 2017 Trade Balance
trade_data_2017 = analysis_temporal_df[['Zone', 'Exports 2017', 'Imports 2017', 'Trade Balance 2017']].set_index('Zone')
sns.heatmap(trade_data_2017.T, annot=True, fmt='.1f', cmap='RdYlGn', center=0, 
           cbar_kws={'label': 'Thousand Tons'}, ax=ax1, linewidths=2, linecolor='black')
ax1.set_title('2017 Trade Profile', fontsize=14, fontweight='bold', pad=15)
ax1.set_ylabel('Metric', fontsize=12, fontweight='bold')

# 2022 Trade Balance
trade_data_2022 = analysis_temporal_df[['Zone', 'Exports 2022', 'Imports 2022', 'Trade Balance 2022']].set_index('Zone')
sns.heatmap(trade_data_2022.T, annot=True, fmt='.1f', cmap='RdYlGn', center=0, 
           cbar_kws={'label': 'Thousand Tons'}, ax=ax2, linewidths=2, linecolor='black')
ax2.set_title('2022 Trade Profile', fontsize=14, fontweight='bold', pad=15)
ax2.set_ylabel('Metric', fontsize=12, fontweight='bold')

plt.suptitle('Trade Balance Analysis: 2017 vs 2022\nGreen = Surplus | Red = Deficit', 
            fontsize=16, fontweight='bold', y=1.05)
plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '09_trade_balance_heatmap.png'), dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Saved: 09_trade_balance_heatmap.png")

# ============================================================================
# VISUALIZATION 10: Comprehensive Dashboard
# ============================================================================
print("10. Creating comprehensive dashboard...")
fig = plt.figure(figsize=(20, 12))
gs = GridSpec(3, 3, figure=fig, hspace=0.4, wspace=0.3)

# Panel 1: Self-Reliance by Zone
ax1 = fig.add_subplot(gs[0, 0])
zones_list = analysis_df['FAF Zone'].str.extract(r'(DC|MD|VA)')[0].tolist()
self_reliance = analysis_df['Self Reliance (%)'].tolist()
bars = ax1.bar(zones_list, self_reliance, color=['#E74C3C', '#F39C12', '#27AE60'], alpha=0.8)
ax1.set_title('Self-Reliance (%)', fontsize=12, fontweight='bold')
ax1.set_ylabel('%')
for bar in bars:
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height, f'{height:.1f}%',
            ha='center', va='bottom', fontsize=9)

# Panel 2: Trade Balance
ax2 = fig.add_subplot(gs[0, 1])
exports = analysis_df['Exports'].tolist()
imports = analysis_df['Imports'].tolist()
trade_balance = [e - i for e, i in zip(exports, imports)]
colors_balance = ['red' if tb < 0 else 'green' for tb in trade_balance]
bars = ax2.bar(zones_list, trade_balance, color=colors_balance, alpha=0.7)
ax2.axhline(y=0, color='black', linestyle='-', linewidth=1)
ax2.set_title('Trade Balance (Exports - Imports)', fontsize=12, fontweight='bold')
ax2.set_ylabel('Thousand Tons')
for bar in bars:
    height = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2., height, f'{height:.0f}',
            ha='center', va='bottom' if height > 0 else 'top', fontsize=9)

# Panel 3: Consumption Sources
ax3 = fig.add_subplot(gs[0, 2])
intra_regional = analysis_df['Intra-Regional'].tolist()
imports = analysis_df['Imports'].tolist()
x_pos = np.arange(len(zones_list))
p1 = ax3.bar(x_pos, intra_regional, label='Local', color='#27AE60', alpha=0.8)
p2 = ax3.bar(x_pos, imports, bottom=intra_regional, label='External', color='#E74C3C', alpha=0.8)
ax3.set_title('Consumption Sources', fontsize=12, fontweight='bold')
ax3.set_ylabel('Thousand Tons')
ax3.set_xticks(x_pos)
ax3.set_xticklabels(zones_list)
ax3.legend(fontsize=9)

# Panel 4: Top Export Commodities
ax4 = fig.add_subplot(gs[1, :2])
top_exports = exports_df.groupby('Commodity')['value'].sum().nlargest(8).reset_index()
bars = ax4.barh(top_exports['Commodity'], top_exports['value'], color='#3498DB', alpha=0.8)
ax4.set_title('Top 8 Export Commodities', fontsize=12, fontweight='bold')
ax4.set_xlabel('Thousand Tons')

# Panel 5: Top Import Commodities  
ax5 = fig.add_subplot(gs[1, 2])
top_imports = imports_df.groupby('Commodity')['value'].sum().nlargest(8).reset_index()
bars = ax5.barh(top_imports['Commodity'], top_imports['value'], color='#E74C3C', alpha=0.8)
ax5.set_title('Top 8 Import Commodities', fontsize=12, fontweight='bold')
ax5.set_xlabel('Thousand Tons')

# Panel 6: Flow Matrix
ax6 = fig.add_subplot(gs[2, :])
flow_matrix = intraregional_df.groupby(['Origin', 'Destination'])['value'].sum().unstack(fill_value=0)
flow_matrix = flow_matrix.reindex(index=zones, columns=zones, fill_value=0)
sns.heatmap(flow_matrix, annot=True, fmt='.0f', cmap='YlOrRd', 
            linewidths=1, cbar_kws={'label': 'Thousand Tons'}, ax=ax6)
ax6.set_title('Intra-Regional Flow Matrix', fontsize=12, fontweight='bold')

plt.suptitle('DMV Region Freight Analysis Dashboard (2017)', fontsize=18, fontweight='bold', y=0.98)
plt.savefig(os.path.join(viz_dir, '10_comprehensive_dashboard.png'), dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Saved: 10_comprehensive_dashboard.png")

# ============================================================================
# VISUALIZATION 11: Regional Self-Reliance Pie Chart (Whole DMV Region)
# ============================================================================
print("11. Creating regional self-reliance pie chart...")
fig, ax = plt.subplots(figsize=(12, 10))

# Calculate total regional values
total_intra_regional = analysis_df['Intra-Regional'].sum()
total_imports = analysis_df['Imports'].sum()
total_consumption = total_intra_regional + total_imports
regional_self_reliance = (total_intra_regional / total_consumption) * 100

# Data for pie chart
sizes = [total_intra_regional, total_imports]
labels = [f'Local/Intra-Regional\n{total_intra_regional:.1f} thousand tons\n({regional_self_reliance:.1f}%)',
          f'External/Imports\n{total_imports:.1f} thousand tons\n({100-regional_self_reliance:.1f}%)']
colors = ['#27AE60', '#E74C3C']
explode = (0.05, 0.05)

# Create pie chart
wedges, texts, autotexts = ax.pie(sizes, explode=explode, labels=labels, colors=colors,
                                    autopct='%1.1f%%', shadow=True, startangle=90,
                                    textprops={'fontsize': 13, 'fontweight': 'bold'})

# Make percentage text larger and white
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontsize(16)
    autotext.set_fontweight('bold')

ax.set_title(f'DMV Regional Self-Reliance (2017)\nTotal Consumption: {total_consumption:.1f} thousand tons', 
            fontsize=16, fontweight='bold', pad=30)

# Add a text box with summary
textstr = f'Regional Self-Reliance: {regional_self_reliance:.1f}%\n\nThe DMV region relies on local\nsupply for {regional_self_reliance:.1f}% of consumption'
props = dict(boxstyle='round', facecolor='wheat', alpha=0.8)
ax.text(-1.5, -1.3, textstr, fontsize=12, verticalalignment='top', bbox=props)

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '11_regional_self_reliance_pie.png'), dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Saved: 11_regional_self_reliance_pie.png")

# ============================================================================
# Summary
# ============================================================================
print("\n" + "=" * 80)
print("VISUALIZATION GENERATION COMPLETE")
print("=" * 80)
print(f"\nAll visualizations saved to: {viz_dir}")
print("\nGenerated Visualizations:")
print("  1. 01_imports_vs_exports_2017.png - Trade flow comparison (2017)")
print("  2. 02_self_reliance.png - Regional self-sufficiency analysis")
print("  3. 03_consumption_breakdown.png - Local vs external sources")
print("  4. 04_export_by_commodity.png - Top 10 export commodities")
print("  5. 05_import_by_commodity.png - Top 10 import commodities")
print("  6. 06_flow_matrix_heatmap.png - Intra-regional freight flows")
print("  7. 07_temporal_comparison_2017_2022.png - 2017 vs 2022 comparison")
print("  8. 08_self_reliance_bubble_chart.png - Self-reliance dynamics over time")
print("  9. 09_trade_balance_heatmap.png - Trade balance analysis")
print(" 10. 10_comprehensive_dashboard.png - Complete overview dashboard")
print(" 11. 11_regional_self_reliance_pie.png - DMV regional self-reliance pie chart")
print("\n" + "=" * 80)
