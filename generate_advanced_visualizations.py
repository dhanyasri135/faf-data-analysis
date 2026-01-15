"""
Advanced FAF Data Visualizations
This script generates additional sophisticated visualizations to reveal
deeper patterns, trends, and relationships in the freight data.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os
from matplotlib.patches import Rectangle, FancyBboxPatch
import matplotlib.patches as mpatches

# Set style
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
exports_file = os.path.join(data_dir, 'faf_selected_subset_Exports.csv')
imports_file = os.path.join(data_dir, 'faf_selected_subset_Imports.csv')
intraregional_file = os.path.join(data_dir, 'faf_selected_subset_IntraRegional.csv')

# Create output directory
viz_dir = os.path.join(data_dir, 'visualizations')
os.makedirs(viz_dir, exist_ok=True)

# Read data
print("Reading data files...")
exports_df = pd.read_csv(exports_file)
imports_df = pd.read_csv(imports_file)
intraregional_df = pd.read_csv(intraregional_file)

# Clean zone and commodity names
def clean_zone_name(zone_name):
    if 'DC Part' in str(zone_name):
        return 'DC'
    elif 'MD Part' in str(zone_name):
        return 'MD'
    elif 'VA Part' in str(zone_name):
        return 'VA'
    return zone_name

def clean_commodity_name(commodity):
    return commodity.split('-')[1] if '-' in commodity else commodity

exports_df['Zone'] = exports_df['dms_orig'].apply(clean_zone_name)
imports_df['Zone'] = imports_df['dms_dest'].apply(clean_zone_name)
intraregional_df['Origin'] = intraregional_df['dms_orig'].apply(clean_zone_name)
intraregional_df['Destination'] = intraregional_df['dms_dest'].apply(clean_zone_name)

exports_df['Commodity'] = exports_df['sctg2'].apply(clean_commodity_name)
imports_df['Commodity'] = imports_df['sctg2'].apply(clean_commodity_name)
intraregional_df['Commodity'] = intraregional_df['sctg2'].apply(clean_commodity_name)

print("Generating advanced visualizations...\n")

# ========== VIZ 1: Sankey-style Flow Diagram ==========
print("1. Creating Sankey-style flow diagram...")
fig, ax = plt.subplots(figsize=(16, 10))

# Calculate flows
self_loop = intraregional_df[intraregional_df['Origin'] == intraregional_df['Destination']]
inter_regional = intraregional_df[intraregional_df['Origin'] != intraregional_df['Destination']]

# Position boxes for each zone
box_width = 0.15
box_height = 0.25
zones = ['DC', 'MD', 'VA']
colors_zone = {'DC': '#E74C3C', 'MD': '#F39C12', 'VA': '#27AE60'}

# Production (left), Consumption (right)
production_x = 0.1
consumption_x = 0.75

zone_positions = {
    'DC': 0.7,
    'MD': 0.4,
    'VA': 0.1
}

# Calculate production and consumption for each zone
production = {}
consumption = {}

for zone in zones:
    # Production = Exports + Intra-regional flows out + Self loop
    prod_export = exports_df[exports_df['Zone'] == zone]['thousand tons in 2017'].sum()
    prod_intra_out = inter_regional[inter_regional['Origin'] == zone]['thousand tons in 2017'].sum()
    prod_self = self_loop[self_loop['Origin'] == zone]['thousand tons in 2017'].sum()
    production[zone] = prod_export + prod_intra_out + prod_self
    
    # Consumption = Imports + Intra-regional flows in + Self loop
    cons_import = imports_df[imports_df['Zone'] == zone]['thousand tons in 2017'].sum()
    cons_intra_in = inter_regional[inter_regional['Destination'] == zone]['thousand tons in 2017'].sum()
    cons_self = prod_self
    consumption[zone] = cons_import + cons_intra_in + cons_self

# Draw boxes
for zone in zones:
    y_pos = zone_positions[zone]
    
    # Production box
    prod_box = FancyBboxPatch((production_x, y_pos), box_width, box_height,
                              boxstyle="round,pad=0.01", 
                              facecolor=colors_zone[zone], alpha=0.7, edgecolor='black', linewidth=2)
    ax.add_patch(prod_box)
    ax.text(production_x + box_width/2, y_pos + box_height/2, 
            f'{zone}\nProduction\n{production[zone]:.0f}K tons',
            ha='center', va='center', fontsize=11, fontweight='bold', color='white')
    
    # Consumption box
    cons_box = FancyBboxPatch((consumption_x, y_pos), box_width, box_height,
                              boxstyle="round,pad=0.01",
                              facecolor=colors_zone[zone], alpha=0.7, edgecolor='black', linewidth=2)
    ax.add_patch(cons_box)
    ax.text(consumption_x + box_width/2, y_pos + box_height/2,
            f'{zone}\nConsumption\n{consumption[zone]:.0f}K tons',
            ha='center', va='center', fontsize=11, fontweight='bold', color='white')

# Draw flows between production and consumption
flow_data = []
for zone_from in zones:
    for zone_to in zones:
        flow = inter_regional[(inter_regional['Origin'] == zone_from) & 
                              (inter_regional['Destination'] == zone_to)]['thousand tons in 2017'].sum()
        if flow > 0:
            flow_data.append((zone_from, zone_to, flow))

# Self-loop flows
for zone in zones:
    flow = self_loop[self_loop['Origin'] == zone]['thousand tons in 2017'].sum()
    if flow > 0:
        flow_data.append((zone, zone, flow))

# Draw flow lines
for origin, dest, volume in flow_data:
    y_orig = zone_positions[origin] + box_height/2
    y_dest = zone_positions[dest] + box_height/2
    
    x_start = production_x + box_width
    x_end = consumption_x
    
    # Line width based on volume
    line_width = max(1, volume / 50)
    
    if origin == dest:
        # Self-loop: curved line
        ax.plot([x_start, x_end], [y_orig, y_dest], 
               linewidth=line_width, color=colors_zone[origin], alpha=0.6)
    else:
        # Inter-regional: straight line
        ax.plot([x_start, x_end], [y_orig, y_dest],
               linewidth=line_width, color='gray', alpha=0.5)
    
    # Add label
    mid_x = (x_start + x_end) / 2
    mid_y = (y_orig + y_dest) / 2
    ax.text(mid_x, mid_y, f'{volume:.0f}', 
           fontsize=8, ha='center', va='center',
           bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))

ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis('off')
ax.set_title('Agricultural Freight Flow: Production to Consumption (2017)\nLine width represents flow volume',
            fontsize=16, fontweight='bold', pad=20)

# Add legend
ax.text(0.5, 0.05, 'Self-loop flows (same color) | Inter-regional flows (gray)',
       ha='center', fontsize=10, style='italic')

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '10_sankey_style_flow.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 10_sankey_style_flow.png")
plt.close()

# ========== VIZ 2: Commodity Market Share Analysis ==========
print("2. Creating commodity market share analysis...")
fig, axes = plt.subplots(2, 3, figsize=(18, 12))

commodities = sorted(exports_df['Commodity'].unique())

for idx, commodity in enumerate(commodities):
    row = idx // 3
    col = idx % 3
    ax = axes[row, col]
    
    # Get data for this commodity
    exp_data = exports_df[exports_df['Commodity'] == commodity].groupby('Zone')['thousand tons in 2017'].sum()
    imp_data = imports_df[imports_df['Commodity'] == commodity].groupby('Zone')['thousand tons in 2017'].sum()
    
    # Combine
    zones_list = ['DC', 'MD', 'VA']
    exports_vals = [exp_data.get(z, 0) for z in zones_list]
    imports_vals = [imp_data.get(z, 0) for z in zones_list]
    
    x = np.arange(len(zones_list))
    width = 0.35
    
    ax.bar(x - width/2, exports_vals, width, label='Exports', color='#3498DB', alpha=0.8)
    ax.bar(x + width/2, imports_vals, width, label='Imports', color='#E74C3C', alpha=0.8)
    
    ax.set_title(commodity, fontsize=12, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(zones_list)
    ax.set_ylabel('Thousand Tons', fontsize=9)
    ax.legend(fontsize=8)
    ax.grid(axis='y', alpha=0.3)

plt.suptitle('Commodity-Level Trade Analysis by Zone (2017)\nExports vs Imports for Each Agricultural Product',
            fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '11_commodity_market_share.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 11_commodity_market_share.png")
plt.close()

# ========== VIZ 3: Trade Dependency Network ==========
print("3. Creating trade dependency network...")
fig, ax = plt.subplots(figsize=(14, 10))

# Calculate dependency ratios
dependency_matrix = np.zeros((3, 3))
zones_idx = {'DC': 0, 'MD': 1, 'VA': 2}

for _, row in inter_regional.iterrows():
    origin = row['Origin']
    dest = row['Destination']
    volume = row['thousand tons in 2017']
    dependency_matrix[zones_idx[dest], zones_idx[origin]] += volume

# Calculate total consumption for each zone
total_consumption = dependency_matrix.sum(axis=1)

# Create dependency percentage matrix
dependency_pct = np.zeros_like(dependency_matrix)
for i in range(3):
    if total_consumption[i] > 0:
        dependency_pct[i, :] = (dependency_matrix[i, :] / total_consumption[i]) * 100

# Create circular plot
angles = np.linspace(0, 2*np.pi, 4)
positions_circular = {}
for i, zone in enumerate(['DC', 'MD', 'VA']):
    positions_circular[zone] = (np.cos(angles[i]), np.sin(angles[i]))

# Draw zones
for zone, (x, y) in positions_circular.items():
    circle = plt.Circle((x, y), 0.15, color=colors_zone[zone], alpha=0.7, linewidth=3, edgecolor='black')
    ax.add_patch(circle)
    ax.text(x, y, f'{zone}\n{total_consumption[zones_idx[zone]]:.0f}K', 
           ha='center', va='center', fontsize=14, fontweight='bold', color='white')

# Draw dependency arrows
for dest_zone in zones:
    for orig_zone in zones:
        if orig_zone != dest_zone:
            dep_pct = dependency_pct[zones_idx[dest_zone], zones_idx[orig_zone]]
            if dep_pct > 5:  # Only show significant dependencies
                x1, y1 = positions_circular[orig_zone]
                x2, y2 = positions_circular[dest_zone]
                
                # Calculate arrow position
                dx = x2 - x1
                dy = y2 - y1
                length = np.sqrt(dx**2 + dy**2)
                dx_norm = dx / length
                dy_norm = dy / length
                
                # Start and end points (offset from circle edge)
                start_x = x1 + dx_norm * 0.15
                start_y = y1 + dy_norm * 0.15
                end_x = x2 - dx_norm * 0.15
                end_y = y2 - dy_norm * 0.15
                
                arrow_width = max(0.002, dep_pct / 15)
                
                ax.annotate('', xy=(end_x, end_y), xytext=(start_x, start_y),
                           arrowprops=dict(arrowstyle='->', lw=arrow_width*50,
                                         color=colors_zone[orig_zone], alpha=0.6))
                
                # Add percentage label
                mid_x = (start_x + end_x) / 2
                mid_y = (start_y + end_y) / 2
                ax.text(mid_x, mid_y, f'{dep_pct:.1f}%',
                       fontsize=10, fontweight='bold',
                       bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.9))

ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)
ax.set_aspect('equal')
ax.axis('off')
ax.set_title('Trade Dependency Network\nPercentage of each zone\'s consumption sourced from others',
            fontsize=16, fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '12_trade_dependency_network.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 12_trade_dependency_network.png")
plt.close()

# ========== VIZ 4: Commodity Concentration Analysis ==========
print("4. Creating commodity concentration analysis...")
fig, axes = plt.subplots(1, 3, figsize=(18, 6))

for idx, zone in enumerate(['DC', 'MD', 'VA']):
    # Combine all flows for this zone
    zone_exports = exports_df[exports_df['Zone'] == zone].copy()
    zone_imports = imports_df[imports_df['Zone'] == zone].copy()
    zone_self = self_loop[self_loop['Origin'] == zone].copy()
    
    # Total by commodity
    export_by_comm = zone_exports.groupby('Commodity')['thousand tons in 2017'].sum()
    import_by_comm = zone_imports.groupby('Commodity')['thousand tons in 2017'].sum()
    self_by_comm = zone_self.groupby('Commodity')['thousand tons in 2017'].sum()
    
    # Combine all
    all_commodities = pd.DataFrame({
        'Exports': export_by_comm,
        'Imports': import_by_comm,
        'Self-Loop': self_by_comm
    }).fillna(0)
    
    all_commodities['Total'] = all_commodities.sum(axis=1)
    all_commodities = all_commodities.sort_values('Total', ascending=False)
    
    # Stacked bar chart
    bottom_exp = np.zeros(len(all_commodities))
    bottom_imp = all_commodities['Exports'].values
    bottom_self = bottom_imp + all_commodities['Imports'].values
    
    axes[idx].bar(range(len(all_commodities)), all_commodities['Exports'], 
                  label='Exports', color='#3498DB', alpha=0.8)
    axes[idx].bar(range(len(all_commodities)), all_commodities['Imports'],
                  bottom=bottom_imp, label='Imports', color='#E74C3C', alpha=0.8)
    axes[idx].bar(range(len(all_commodities)), all_commodities['Self-Loop'],
                  bottom=bottom_self, label='Self-Loop', color='#27AE60', alpha=0.8)
    
    axes[idx].set_xticks(range(len(all_commodities)))
    axes[idx].set_xticklabels(all_commodities.index, rotation=45, ha='right', fontsize=9)
    axes[idx].set_ylabel('Thousand Tons', fontsize=11, fontweight='bold')
    axes[idx].set_title(f'{zone} - Total Commodity Activity', fontsize=12, fontweight='bold')
    axes[idx].legend(fontsize=9)
    axes[idx].grid(axis='y', alpha=0.3)

plt.suptitle('Commodity Concentration by Zone\nTotal freight activity (Exports + Imports + Self-Loop)',
            fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '13_commodity_concentration.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 13_commodity_concentration.png")
plt.close()

# ========== VIZ 5: Trade Balance by Commodity ==========
print("5. Creating trade balance by commodity...")
fig, ax = plt.subplots(figsize=(14, 8))

# Calculate trade balance for each zone-commodity pair
trade_balance_data = []

for zone in ['DC', 'MD', 'VA']:
    zone_exp = exports_df[exports_df['Zone'] == zone].groupby('Commodity')['thousand tons in 2017'].sum()
    zone_imp = imports_df[imports_df['Zone'] == zone].groupby('Commodity')['thousand tons in 2017'].sum()
    
    for commodity in commodities:
        exp_val = zone_exp.get(commodity, 0)
        imp_val = zone_imp.get(commodity, 0)
        balance = exp_val - imp_val
        trade_balance_data.append({
            'Zone': zone,
            'Commodity': commodity,
            'Balance': balance,
            'Exports': exp_val,
            'Imports': imp_val
        })

tb_df = pd.DataFrame(trade_balance_data)
tb_pivot = tb_df.pivot(index='Commodity', columns='Zone', values='Balance')

# Create diverging bar chart
x = np.arange(len(tb_pivot.index))
width = 0.25

for i, zone in enumerate(['DC', 'MD', 'VA']):
    values = tb_pivot[zone].values
    colors_bars = ['#27AE60' if v > 0 else '#E74C3C' for v in values]
    
    bars = ax.bar(x + i*width, values, width, label=zone, alpha=0.8)
    
    # Color each bar individually
    for bar, color in zip(bars, colors_bars):
        bar.set_color(color)

ax.axhline(y=0, color='black', linewidth=2)
ax.set_xlabel('Commodity', fontsize=12, fontweight='bold')
ax.set_ylabel('Trade Balance (Thousand Tons)', fontsize=12, fontweight='bold')
ax.set_title('Trade Balance by Commodity and Zone (2017)\nGreen = Net Exporter, Red = Net Importer',
            fontsize=14, fontweight='bold', pad=20)
ax.set_xticks(x + width)
ax.set_xticklabels(tb_pivot.index, rotation=45, ha='right')
ax.legend()
ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '14_trade_balance_by_commodity.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 14_trade_balance_by_commodity.png")
plt.close()

# ========== VIZ 6: Flow Intensity Matrix with Annotations ==========
print("6. Creating detailed flow intensity matrix...")
fig, ax = plt.subplots(figsize=(12, 10))

# Create detailed flow matrix with all data
flow_detail = intraregional_df.groupby(['Origin', 'Destination'])['thousand tons in 2017'].sum().reset_index()
flow_pivot_detail = flow_detail.pivot(index='Origin', columns='Destination', values='thousand tons in 2017').fillna(0)

# Ensure all zones present
for zone in ['DC', 'MD', 'VA']:
    if zone not in flow_pivot_detail.index:
        flow_pivot_detail.loc[zone] = 0
    if zone not in flow_pivot_detail.columns:
        flow_pivot_detail[zone] = 0

flow_pivot_detail = flow_pivot_detail.loc[['DC', 'MD', 'VA'], ['DC', 'MD', 'VA']]

# Create custom annotations with percentages
annotations = []
for i, origin in enumerate(['DC', 'MD', 'VA']):
    row_total = flow_pivot_detail.loc[origin].sum()
    for j, dest in enumerate(['DC', 'MD', 'VA']):
        value = flow_pivot_detail.loc[origin, dest]
        if row_total > 0:
            pct = (value / row_total) * 100
            annotations.append(f'{value:.0f}\n({pct:.1f}%)')
        else:
            annotations.append('0\n(0%)')

annotations_matrix = np.array(annotations).reshape(3, 3)

sns.heatmap(flow_pivot_detail, annot=annotations_matrix, fmt='', cmap='YlOrRd',
           linewidths=2, linecolor='white', square=True, ax=ax,
           cbar_kws={'label': 'Thousand Tons', 'shrink': 0.8},
           vmin=0, vmax=flow_pivot_detail.values.max())

ax.set_title('Detailed Intraregional Flow Matrix\nValues show tons and percentage of origin\'s total output',
            fontsize=14, fontweight='bold', pad=20)
ax.set_xlabel('Destination Zone', fontsize=12, fontweight='bold')
ax.set_ylabel('Origin Zone', fontsize=12, fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '15_detailed_flow_matrix.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 15_detailed_flow_matrix.png")
plt.close()

# ========== VIZ 7: Comparative Radar Chart ==========
print("7. Creating comparative radar chart...")
fig, ax = plt.subplots(figsize=(12, 12), subplot_kw=dict(projection='polar'))

# Metrics for each zone
metrics = ['Exports', 'Imports', 'Self-Loop', 'Outbound Inter-regional', 'Inbound Inter-regional', 'Total Activity']

zone_metrics = {}
for zone in ['DC', 'MD', 'VA']:
    exports_val = exports_df[exports_df['Zone'] == zone]['thousand tons in 2017'].sum()
    imports_val = imports_df[imports_df['Zone'] == zone]['thousand tons in 2017'].sum()
    self_loop_val = self_loop[self_loop['Origin'] == zone]['thousand tons in 2017'].sum()
    outbound_val = inter_regional[inter_regional['Origin'] == zone]['thousand tons in 2017'].sum()
    inbound_val = inter_regional[inter_regional['Destination'] == zone]['thousand tons in 2017'].sum()
    total_val = exports_val + imports_val + self_loop_val + outbound_val + inbound_val
    
    zone_metrics[zone] = [exports_val, imports_val, self_loop_val, outbound_val, inbound_val, total_val]

# Normalize to 0-100 scale for better visualization
max_values = np.max([zone_metrics[z] for z in ['DC', 'MD', 'VA']], axis=0)
zone_metrics_norm = {}
for zone in ['DC', 'MD', 'VA']:
    zone_metrics_norm[zone] = [(zone_metrics[zone][i] / max_values[i]) * 100 if max_values[i] > 0 else 0 
                                for i in range(len(metrics))]

# Number of variables
num_vars = len(metrics)
angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
angles += angles[:1]  # Complete the circle

# Plot for each zone
colors_radar = {'DC': '#E74C3C', 'MD': '#F39C12', 'VA': '#27AE60'}
for zone in ['DC', 'MD', 'VA']:
    values = zone_metrics_norm[zone]
    values += values[:1]  # Complete the circle
    
    ax.plot(angles, values, 'o-', linewidth=2, label=zone, color=colors_radar[zone])
    ax.fill(angles, values, alpha=0.15, color=colors_radar[zone])

# Fix axis
ax.set_xticks(angles[:-1])
ax.set_xticklabels(metrics, fontsize=10)
ax.set_ylim(0, 100)
ax.set_yticks([25, 50, 75, 100])
ax.set_yticklabels(['25%', '50%', '75%', '100%'], fontsize=9)
ax.grid(True)

ax.set_title('Comparative Freight Activity Profile\nNormalized metrics (% of maximum)',
            fontsize=14, fontweight='bold', pad=30)
ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1), fontsize=12)

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '16_comparative_radar.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 16_comparative_radar.png")
plt.close()

# ========== VIZ 8: Time-series style progression (simulated) ==========
print("8. Creating commodity flow comparison matrix...")
fig, axes = plt.subplots(3, 2, figsize=(16, 14))

flow_types = ['Exports', 'Imports']

for row_idx, zone in enumerate(['DC', 'MD', 'VA']):
    for col_idx, flow_type in enumerate(flow_types):
        ax = axes[row_idx, col_idx]
        
        if flow_type == 'Exports':
            data = exports_df[exports_df['Zone'] == zone]
        else:
            data = imports_df[imports_df['Zone'] == zone]
        
        comm_data = data.groupby('Commodity')['thousand tons in 2017'].sum().sort_values(ascending=True)
        
        if len(comm_data) > 0:
            colors_bar = plt.cm.viridis(np.linspace(0.3, 0.9, len(comm_data)))
            bars = ax.barh(comm_data.index, comm_data.values, color=colors_bar, alpha=0.8)
            
            # Add value labels
            for i, (commodity, value) in enumerate(comm_data.items()):
                ax.text(value, i, f' {value:.1f}', va='center', fontsize=9)
            
            ax.set_xlabel('Thousand Tons', fontsize=10, fontweight='bold')
            ax.set_title(f'{zone} - {flow_type}', fontsize=12, fontweight='bold')
            ax.grid(axis='x', alpha=0.3)
        else:
            ax.text(0.5, 0.5, 'No Data', ha='center', va='center', fontsize=14, transform=ax.transAxes)
            ax.set_title(f'{zone} - {flow_type}', fontsize=12, fontweight='bold')

plt.suptitle('Complete Commodity Breakdown Matrix\nExports and Imports by Zone and Commodity Type',
            fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '17_commodity_flow_matrix.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 17_commodity_flow_matrix.png")
plt.close()

print("\n" + "="*80)
print("All advanced visualizations generated successfully!")
print(f"Location: {viz_dir}")
print("="*80)
print("\nNew visualizations:")
print("  10. Sankey-style flow diagram - Production to consumption flows")
print("  11. Commodity market share - Trade analysis per commodity")
print("  12. Trade dependency network - Inter-regional dependencies")
print("  13. Commodity concentration - Total activity by commodity")
print("  14. Trade balance by commodity - Net position per product")
print("  15. Detailed flow matrix - Enhanced heatmap with percentages")
print("  16. Comparative radar chart - Multi-metric profile comparison")
print("  17. Commodity flow matrix - Complete breakdown grid")
print("="*80)
