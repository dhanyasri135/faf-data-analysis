"""
Temporal Comparison Visualizations (2017 vs 2022)
This script generates visualizations comparing freight patterns between 2017 and 2022.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# Set style
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (14, 10)
plt.rcParams['font.size'] = 11
plt.rcParams['font.weight'] = 'bold'
plt.rcParams['axes.labelweight'] = 'bold'
plt.rcParams['axes.labelsize'] = 13
plt.rcParams['xtick.labelsize'] = 12
plt.rcParams['ytick.labelsize'] = 12
plt.rcParams['font.size'] = 10

# Define file paths
data_dir = os.path.dirname(os.path.abspath(__file__))
exports_file = os.path.join(data_dir, 'faf_selected_subset_ExportFlows_2017 adn 2022.csv')
imports_file = os.path.join(data_dir, 'faf_selected_subset_Import Flows_2017 and 2022.csv')
analysis_file = os.path.join(data_dir, 'FAF_Zone_Analysis_2017_2022.xlsx')

viz_dir = os.path.join(data_dir, 'visualizations')
os.makedirs(viz_dir, exist_ok=True)

# Read data
print("Reading data files...")
exports_df = pd.read_csv(exports_file)
imports_df = pd.read_csv(imports_file)
analysis_df = pd.read_excel(analysis_file)

# Clean zone names
def clean_zone_name(zone_name):
    if 'DC Part' in str(zone_name):
        return 'DC'
    elif 'MD Part' in str(zone_name):
        return 'MD'
    elif 'VA Part' in str(zone_name):
        return 'VA'
    return zone_name

analysis_df['Zone'] = analysis_df['FAF Zone'].apply(clean_zone_name)
exports_df['Zone'] = exports_df['dms_orig'].apply(clean_zone_name)
imports_df['Zone'] = imports_df['dms_dest'].apply(clean_zone_name)

# Clean commodity names
def clean_commodity_name(commodity):
    return commodity.split('-')[1] if '-' in commodity else commodity

exports_df['Commodity'] = exports_df['sctg2'].apply(clean_commodity_name)
imports_df['Commodity'] = imports_df['sctg2'].apply(clean_commodity_name)

zones = ['DC', 'MD', 'VA']
colors_zone = {'DC': '#E74C3C', 'MD': '#F39C12', 'VA': '#27AE60'}

print("Generating temporal comparison visualizations...\n")

# ========== VIZ 1: Imports vs Exports vs Consumption (2017 vs 2022) ==========
print("1. Creating temporal comparison of trade flows...")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 7))

x = np.arange(len(zones))
width = 0.25

# 2017 data
imports_2017 = [analysis_df[analysis_df['Zone'] == z]['Imports 2017'].values[0] for z in zones]
exports_2017 = [analysis_df[analysis_df['Zone'] == z]['Exports 2017'].values[0] for z in zones]
consumption_2017 = [analysis_df[analysis_df['Zone'] == z]['Consumption 2017'].values[0] for z in zones]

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
imports_2022 = [analysis_df[analysis_df['Zone'] == z]['Imports 2022'].values[0] for z in zones]
exports_2022 = [analysis_df[analysis_df['Zone'] == z]['Exports 2022'].values[0] for z in zones]
consumption_2022 = [analysis_df[analysis_df['Zone'] == z]['Consumption 2022'].values[0] for z in zones]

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

plt.suptitle('Trade Flow Comparison: 2017 vs 2022', fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '01_imports_vs_exports.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 01_imports_vs_exports.png (updated)")
plt.close()

# ========== VIZ 2: Self-Reliance Comparison ==========
print("2. Creating self-reliance temporal comparison...")
fig, ax = plt.subplots(figsize=(12, 7))

sr_2017 = [analysis_df[analysis_df['Zone'] == z]['Self Reliance 2017 (%)'].values[0] for z in zones]
sr_2022 = [analysis_df[analysis_df['Zone'] == z]['Self Reliance 2022 (%)'].values[0] for z in zones]

x = np.arange(len(zones))
width = 0.35

bars1 = ax.bar(x - width/2, sr_2017, width, label='2017', color='#3498DB', alpha=0.8, edgecolor='black', linewidth=1.5)
bars2 = ax.bar(x + width/2, sr_2022, width, label='2022', color='#E74C3C', alpha=0.8, edgecolor='black', linewidth=1.5)

ax.set_xlabel('FAF Zone', fontsize=12, fontweight='bold')
ax.set_ylabel('Self-Reliance (%)', fontsize=12, fontweight='bold')
ax.set_title('Regional Self-Reliance Comparison: 2017 vs 2022\n(Self-Loop / Total Consumption)', 
             fontsize=14, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(zones)
ax.set_ylim(0, 100)
ax.axhline(y=50, color='gray', linestyle='--', linewidth=1, alpha=0.5)
ax.legend(fontsize=11)
ax.grid(axis='y', alpha=0.3)

# Add value labels and change indicators
for i, (bar1, bar2) in enumerate(zip(bars1, bars2)):
    h1, h2 = bar1.get_height(), bar2.get_height()
    change = h2 - h1
    
    ax.text(bar1.get_x() + bar1.get_width()/2., h1,
            f'{h1:.1f}%', ha='center', va='bottom', fontsize=10, fontweight='bold')
    ax.text(bar2.get_x() + bar2.get_width()/2., h2,
            f'{h2:.1f}%', ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    # Arrow showing change
    arrow_color = '#27AE60' if change > 0 else '#E74C3C'
    arrow_symbol = '↑' if change > 0 else '↓'
    ax.text(x[i], max(h1, h2) + 5, f'{arrow_symbol} {abs(change):.1f}pp',
            ha='center', fontsize=10, fontweight='bold', color=arrow_color)

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '02_self_reliance.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 02_self_reliance.png (updated)")
plt.close()

# ========== VIZ 3: Growth Rate Analysis ==========
print("3. Creating growth rate analysis...")
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

metrics = [
    ('Exports Growth (%)', 'Exports Growth Rate (2017→2022)', axes[0, 0]),
    ('Imports Growth (%)', 'Imports Growth Rate (2017→2022)', axes[0, 1]),
    ('Self Loop Growth (%)', 'Self-Loop Growth Rate (2017→2022)', axes[1, 0]),
    ('Consumption Growth (%)', 'Consumption Growth Rate (2017→2022)', axes[1, 1])
]

for metric, title, ax in metrics:
    values = [analysis_df[analysis_df['Zone'] == z][metric].values[0] for z in zones]
    colors = ['#27AE60' if v > 0 else '#E74C3C' for v in values]
    
    bars = ax.bar(zones, values, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax.axhline(y=0, color='black', linewidth=2)
    ax.set_ylabel('Growth Rate (%)', fontsize=11, fontweight='bold')
    ax.set_title(title, fontsize=12, fontweight='bold')
    ax.grid(axis='y', alpha=0.3)
    
    # Add value labels
    for bar, val in zip(bars, values):
        height = bar.get_height()
        label_pos = height + (2 if height > 0 else -2)
        ax.text(bar.get_x() + bar.get_width()/2., label_pos,
                f'{val:.1f}%', ha='center', va='bottom' if height > 0 else 'top',
                fontsize=10, fontweight='bold')

plt.suptitle('Growth Rate Analysis by Metric (2017→2022)', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '18_growth_rate_analysis.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 18_growth_rate_analysis.png")
plt.close()

# ========== VIZ 4: Commodity-Level Temporal Comparison ==========
print("4. Creating commodity-level temporal comparison...")
fig, axes = plt.subplots(2, 3, figsize=(18, 12))

commodities = sorted(exports_df['Commodity'].unique())

for idx, commodity in enumerate(commodities):
    row = idx // 3
    col = idx % 3
    ax = axes[row, col]
    
    # Export data
    exp_2017 = exports_df[exports_df['Commodity'] == commodity].groupby('Zone')['thousand tons in 2017'].sum()
    exp_2022 = exports_df[exports_df['Commodity'] == commodity].groupby('Zone')['thousand tons in 2022'].sum()
    
    # Import data
    imp_2017 = imports_df[imports_df['Commodity'] == commodity].groupby('Zone')['thousand tons in 2017'].sum()
    imp_2022 = imports_df[imports_df['Commodity'] == commodity].groupby('Zone')['thousand tons in 2022'].sum()
    
    x = np.arange(len(zones))
    width = 0.2
    
    # Plot bars
    for i, zone in enumerate(zones):
        ax.bar(i - 1.5*width, exp_2017.get(zone, 0), width, color='#3498DB', alpha=0.8, label='Exp 2017' if i == 0 else '')
        ax.bar(i - 0.5*width, exp_2022.get(zone, 0), width, color='#3498DB', alpha=0.5, label='Exp 2022' if i == 0 else '')
        ax.bar(i + 0.5*width, imp_2017.get(zone, 0), width, color='#E74C3C', alpha=0.8, label='Imp 2017' if i == 0 else '')
        ax.bar(i + 1.5*width, imp_2022.get(zone, 0), width, color='#E74C3C', alpha=0.5, label='Imp 2022' if i == 0 else '')
    
    ax.set_title(commodity, fontsize=11, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(zones)
    ax.set_ylabel('Thousand Tons', fontsize=9)
    if idx == 0:
        ax.legend(fontsize=8, loc='upper left')
    ax.grid(axis='y', alpha=0.3)

plt.suptitle('Commodity-Level Trade Comparison: 2017 vs 2022\nDark = 2017, Light = 2022',
            fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '19_commodity_temporal_comparison.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 19_commodity_temporal_comparison.png")
plt.close()

# ========== VIZ 5: Trade Balance Temporal Comparison ==========
print("5. Creating trade balance temporal comparison...")
fig, ax = plt.subplots(figsize=(14, 8))

# Calculate trade balance
tb_2017 = []
tb_2022 = []
for zone in zones:
    exp_17 = analysis_df[analysis_df['Zone'] == zone]['Exports 2017'].values[0]
    imp_17 = analysis_df[analysis_df['Zone'] == zone]['Imports 2017'].values[0]
    exp_22 = analysis_df[analysis_df['Zone'] == zone]['Exports 2022'].values[0]
    imp_22 = analysis_df[analysis_df['Zone'] == zone]['Imports 2022'].values[0]
    
    tb_2017.append(exp_17 - imp_17)
    tb_2022.append(exp_22 - imp_22)

x = np.arange(len(zones))
width = 0.35

bars1 = ax.bar(x - width/2, tb_2017, width, label='2017', alpha=0.8, edgecolor='black', linewidth=1.5)
bars2 = ax.bar(x + width/2, tb_2022, width, label='2022', alpha=0.8, edgecolor='black', linewidth=1.5)

# Color bars based on positive/negative
for bars in [bars1, bars2]:
    for bar in bars:
        if bar.get_height() > 0:
            bar.set_color('#27AE60')
        else:
            bar.set_color('#E74C3C')

ax.axhline(y=0, color='black', linewidth=2)
ax.set_xlabel('FAF Zone', fontsize=12, fontweight='bold')
ax.set_ylabel('Trade Balance (Thousand Tons)', fontsize=12, fontweight='bold')
ax.set_title('Trade Balance Comparison: 2017 vs 2022\nExports minus Imports', 
             fontsize=14, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(zones)
ax.legend(fontsize=11)
ax.grid(axis='y', alpha=0.3)

# Add value labels
for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        label_pos = height + (30 if height > 0 else -30)
        ax.text(bar.get_x() + bar.get_width()/2., label_pos,
                f'{height:.0f}', ha='center', va='bottom' if height > 0 else 'top',
                fontsize=10, fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '07_trade_balance.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 07_trade_balance.png (updated)")
plt.close()

# ========== VIZ 6: Consumption Breakdown Temporal ==========
print("6. Creating consumption breakdown temporal comparison...")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))

# 2017 data
self_loop_2017 = [analysis_df[analysis_df['Zone'] == z]['Self Loop 2017'].values[0] for z in zones]
imports_2017_data = [analysis_df[analysis_df['Zone'] == z]['Imports 2017'].values[0] for z in zones]

x = np.arange(len(zones))
width = 0.6

bars1_1 = ax1.bar(x, self_loop_2017, width, label='Self-Loop (Local)', color='#27AE60', alpha=0.8)
bars1_2 = ax1.bar(x, imports_2017_data, width, bottom=self_loop_2017, label='Imports (External)', color='#3498DB', alpha=0.8)

ax1.set_xlabel('FAF Zone', fontsize=12, fontweight='bold')
ax1.set_ylabel('Thousand Tons', fontsize=12, fontweight='bold')
ax1.set_title('2017 Consumption Sources', fontsize=14, fontweight='bold')
ax1.set_xticks(x)
ax1.set_xticklabels(zones)
ax1.legend(fontsize=11, loc='upper left')
ax1.grid(axis='y', alpha=0.3)

# Add total labels
for i, zone in enumerate(zones):
    total = self_loop_2017[i] + imports_2017_data[i]
    ax1.text(i, total, f'{total:.0f}', ha='center', va='bottom', fontsize=10, fontweight='bold')

# 2022 data
self_loop_2022 = [analysis_df[analysis_df['Zone'] == z]['Self Loop 2022'].values[0] for z in zones]
imports_2022_data = [analysis_df[analysis_df['Zone'] == z]['Imports 2022'].values[0] for z in zones]

bars2_1 = ax2.bar(x, self_loop_2022, width, label='Self-Loop (Local)', color='#27AE60', alpha=0.8)
bars2_2 = ax2.bar(x, imports_2022_data, width, bottom=self_loop_2022, label='Imports (External)', color='#3498DB', alpha=0.8)

ax2.set_xlabel('FAF Zone', fontsize=12, fontweight='bold')
ax2.set_ylabel('Thousand Tons', fontsize=12, fontweight='bold')
ax2.set_title('2022 Consumption Sources', fontsize=14, fontweight='bold')
ax2.set_xticks(x)
ax2.set_xticklabels(zones)
ax2.legend(fontsize=11, loc='upper left')
ax2.grid(axis='y', alpha=0.3)

# Add total labels
for i, zone in enumerate(zones):
    total = self_loop_2022[i] + imports_2022_data[i]
    ax2.text(i, total, f'{total:.0f}', ha='center', va='bottom', fontsize=10, fontweight='bold')

plt.suptitle('Consumption Sources Comparison: 2017 vs 2022', fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(viz_dir, '03_consumption_breakdown.png'), dpi=300, bbox_inches='tight')
print(f"   Saved: 03_consumption_breakdown.png (updated)")
plt.close()

print("\n" + "="*80)
print("All temporal comparison visualizations generated successfully!")
print(f"Location: {viz_dir}")
print("="*80)
print("\nUpdated/New visualizations:")
print("  • 01_imports_vs_exports.png - Now shows 2017 vs 2022 side-by-side")
print("  • 02_self_reliance.png - Temporal comparison with change indicators")
print("  • 03_consumption_breakdown.png - 2017 vs 2022 consumption sources")
print("  • 07_trade_balance.png - Trade balance comparison across years")
print("  • 18_growth_rate_analysis.png - NEW: 4-panel growth rate analysis")
print("  • 19_commodity_temporal_comparison.png - NEW: Commodity-level trends")
print("="*80)
