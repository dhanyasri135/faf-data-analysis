"""
Generate New Interesting Visualizations for FAF Temporal Analysis
Uses corrected data showing DC's 0% self-reliance and regional dynamics (2017-2022)
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from matplotlib.patches import Rectangle
from matplotlib.gridspec import GridSpec

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# Global font size settings
plt.rcParams['font.weight'] = 'bold'
plt.rcParams['axes.labelweight'] = 'bold'
plt.rcParams['axes.labelsize'] = 15
plt.rcParams['xtick.labelsize'] = 12
plt.rcParams['ytick.labelsize'] = 12

# Read the corrected temporal analysis data
df = pd.read_excel('FAF_Zone_Analysis_2017_2022.xlsx')

# Create output directory
import os
os.makedirs('new_visualizations', exist_ok=True)

# Simplify zone names for better readability
df['Zone'] = df['FAF Zone'].apply(lambda x: x.split('(')[0].strip().split()[-2] if '(' in x else x)

print("Generating new visualizations with corrected temporal data...")

# ============================================================================
# VISUALIZATION 1: Self-Reliance Bubble Chart (Size = Consumption)
# ============================================================================
print("1. Creating self-reliance bubble chart...")

fig, ax = plt.subplots(figsize=(14, 10))

zones = df['Zone'].tolist()
colors = ['#e74c3c', '#3498db', '#2ecc71']  # Red for DC, Blue for MD, Green for VA

for idx, (_, row) in enumerate(df.iterrows()):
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

# Add reference lines
ax.axvline(x=50, color='gray', linestyle='--', alpha=0.5, label='50% Self-Reliance')
ax.text(50, ax.get_ylim()[1]*0.95, 'Import Dependent ←  → Self-Reliant', 
       ha='center', fontsize=11, style='italic', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.tight_layout()
plt.savefig('new_visualizations/1_self_reliance_bubble_chart.png', dpi=300, bbox_inches='tight')
plt.close()

# ============================================================================
# VISUALIZATION 2: Trade Balance Heatmap (Exports - Imports)
# ============================================================================
print("2. Creating trade balance heatmap...")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# Calculate trade balance
df['Trade Balance 2017'] = df['Exports 2017'] - df['Imports 2017']
df['Trade Balance 2022'] = df['Exports 2022'] - df['Imports 2022']

# 2017 Trade Balance
trade_data_2017 = df[['Zone', 'Exports 2017', 'Imports 2017', 'Trade Balance 2017']].set_index('Zone')
sns.heatmap(trade_data_2017.T, annot=True, fmt='.1f', cmap='RdYlGn', center=0, 
           cbar_kws={'label': 'Thousand Tons'}, ax=ax1, linewidths=2, linecolor='black')
ax1.set_title('2017 Trade Profile', fontsize=14, fontweight='bold', pad=15)
ax1.set_ylabel('Metric', fontsize=12, fontweight='bold')

# 2022 Trade Balance
trade_data_2022 = df[['Zone', 'Exports 2022', 'Imports 2022', 'Trade Balance 2022']].set_index('Zone')
sns.heatmap(trade_data_2022.T, annot=True, fmt='.1f', cmap='RdYlGn', center=0,
           cbar_kws={'label': 'Thousand Tons'}, ax=ax2, linewidths=2, linecolor='black')
ax2.set_title('2022 Trade Profile', fontsize=14, fontweight='bold', pad=15)
ax2.set_ylabel('Metric', fontsize=12, fontweight='bold')

fig.suptitle('Trade Balance Analysis: Exports vs Imports by Zone\nGreen=Trade Surplus, Red=Trade Deficit', 
            fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('new_visualizations/2_trade_balance_heatmap.png', dpi=300, bbox_inches='tight')
plt.close()

# ============================================================================
# VISUALIZATION 3: Import Dependency Ratio (Imports/Consumption)
# ============================================================================
print("3. Creating import dependency analysis...")

df['Import Dependency 2017 (%)'] = (df['Imports 2017'] / df['Consumption 2017']) * 100
df['Import Dependency 2022 (%)'] = (df['Imports 2022'] / df['Consumption 2022']) * 100

fig, ax = plt.subplots(figsize=(14, 8))

x = np.arange(len(df))
width = 0.35

bars1 = ax.bar(x - width/2, df['Import Dependency 2017 (%)'], width, 
              label='2017', color='#3498db', alpha=0.8, edgecolor='black', linewidth=2)
bars2 = ax.bar(x + width/2, df['Import Dependency 2022 (%)'], width,
              label='2022', color='#e74c3c', alpha=0.8, edgecolor='black', linewidth=2)

# Add value labels
for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
               f'{height:.1f}%', ha='center', va='bottom', fontweight='bold', fontsize=12)

ax.set_xlabel('Zone', fontsize=15, fontweight='bold')
ax.set_ylabel('Import Dependency (%)', fontsize=15, fontweight='bold')
ax.set_title('Import Dependency Ratio by Zone (2017 vs 2022)\nHigher % = Greater Reliance on International Imports', 
            fontsize=16, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(df['Zone'], fontsize=13, fontweight='bold')
ax.legend(fontsize=12, loc='upper left')
ax.grid(True, alpha=0.3, axis='y')

# Add 100% reference line
ax.axhline(y=100, color='red', linestyle='--', linewidth=2, alpha=0.7, label='100% (Fully Import Dependent)')
ax.text(len(df)-0.5, 100, ' DC: 100% Import Dependent', va='bottom', fontsize=10, 
       style='italic', bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))

plt.tight_layout()
plt.savefig('new_visualizations/3_import_dependency_ratio.png', dpi=300, bbox_inches='tight')
plt.close()

# ============================================================================
# VISUALIZATION 4: Regional Flow Sankey (Simplified Network)
# ============================================================================
print("4. Creating regional trade flow network...")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 8))

for ax, year in [(ax1, '2017'), (ax2, '2022')]:
    # Create a circular layout for zones
    angles = np.linspace(0, 2*np.pi, 4)[:-1]  # 3 zones
    radius = 1
    positions = {zone: (radius * np.cos(angle), radius * np.sin(angle)) 
                for zone, angle in zip(df['Zone'], angles)}
    
    # Draw zones as circles
    for zone, (x, y) in positions.items():
        row = df[df['Zone'] == zone].iloc[0]
        consumption = row[f'Consumption {year}']
        
        circle = plt.Circle((x, y), 0.2, color=colors[list(positions.keys()).index(zone)], 
                          alpha=0.7, edgecolor='black', linewidth=3)
        ax.add_patch(circle)
        
        # Zone label
        ax.text(x, y, zone, ha='center', va='center', fontsize=14, fontweight='bold', color='white')
        
        # Metrics around circle
        ax.text(x, y-0.35, f"Consumption:\n{consumption:.0f}K tons", 
               ha='center', va='top', fontsize=9, bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    
    # Draw trade flows (simplified - just show major exporters to importers)
    # VA is major exporter
    va_data = df[df['Zone'] == 'VA']
    if not va_data.empty:
        va_exports = va_data[f'Exports {year}'].iloc[0]
        if va_exports > 50:
            # VA -> MD and DC (approximate)
            for target in ['MD', 'DC']:
                if target in positions:
                    x1, y1 = positions['VA']
                    x2, y2 = positions[target]
                    ax.annotate('', xy=(x2*0.8, y2*0.8), xytext=(x1*0.8, y1*0.8),
                               arrowprops=dict(arrowstyle='->', lw=3, color='green', alpha=0.6))
    
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-1.5, 1.5)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(f'{year} Regional Network\n(Node Size ∝ Consumption)', 
                fontsize=14, fontweight='bold', pad=10)

fig.suptitle('Regional Agricultural Trade Network\nGreen Arrows = Major Export Flows', 
            fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('new_visualizations/4_regional_trade_network.png', dpi=300, bbox_inches='tight')
plt.close()

# ============================================================================
# VISUALIZATION 5: Growth Rate Waterfall Chart
# ============================================================================
print("5. Creating growth rate waterfall chart...")

fig, axes = plt.subplots(3, 1, figsize=(14, 12))

metrics = ['Exports', 'Imports', 'Self Loop', 'Consumption']
colors_waterfall = ['#2ecc71', '#e74c3c', '#f39c12', '#9b59b6']

for idx, (ax, zone) in enumerate(zip(axes, df['Zone'])):
    row = df[df['Zone'] == zone].iloc[0]
    
    growth_rates = [
        row['Exports Growth (%)'],
        row['Imports Growth (%)'],
        row['Self Loop Growth (%)'],
        row['Consumption Growth (%)']
    ]
    
    # Create waterfall
    x_pos = np.arange(len(metrics))
    colors_bar = [colors_waterfall[i] if gr >= 0 else '#e74c3c' for i, gr in enumerate(growth_rates)]
    
    bars = ax.bar(x_pos, growth_rates, color=colors_bar, alpha=0.8, edgecolor='black', linewidth=2)
    
    # Add value labels
    for i, (bar, val) in enumerate(zip(bars, growth_rates)):
        ax.text(bar.get_x() + bar.get_width()/2., val,
               f'{val:+.1f}%', ha='center', va='bottom' if val >= 0 else 'top',
               fontweight='bold', fontsize=12)
    
    ax.axhline(y=0, color='black', linewidth=2)
    ax.set_xticks(x_pos)
    ax.set_xticklabels(metrics, fontsize=12, fontweight='bold')
    ax.set_ylabel('Growth Rate (%)', fontsize=13, fontweight='bold')
    ax.set_title(f'{zone} Part: Temporal Changes (2017→2022)', fontsize=13, fontweight='bold', pad=10)
    ax.grid(True, alpha=0.3, axis='y')
    
    # Add zone-specific annotations
    if zone == 'DC':
        ax.text(len(metrics)-0.5, ax.get_ylim()[1]*0.8, 
               'Zero Self-Reliance:\nFully Import Dependent', 
               fontsize=10, style='italic', bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))

fig.suptitle('Comprehensive Growth Analysis by Zone\nGreen=Growth, Red=Decline', 
            fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('new_visualizations/5_growth_waterfall_by_zone.png', dpi=300, bbox_inches='tight')
plt.close()

# ============================================================================
# VISUALIZATION 6: Self-Reliance Trajectory (Line Plot with Confidence Bands)
# ============================================================================
print("6. Creating self-reliance trajectory plot...")

fig, ax = plt.subplots(figsize=(14, 8))

years = [2017, 2022]

for idx, zone in enumerate(df['Zone']):
    row = df[df['Zone'] == zone].iloc[0]
    values = [row['Self Reliance 2017 (%)'], row['Self Reliance 2022 (%)']]
    
    # Plot line
    ax.plot(years, values, marker='o', markersize=15, linewidth=4, 
           label=f'{zone} Part', color=colors[idx], alpha=0.8)
    
    # Add value labels
    for year, val in zip(years, values):
        ax.text(year, val, f'  {val:.1f}%', fontsize=12, fontweight='bold', 
               va='center', ha='left' if year == 2017 else 'right')
    
    # Calculate trend
    change = values[1] - values[0]
    trend = '↑' if change > 0 else '↓' if change < 0 else '→'
    ax.text(2019.5, np.mean(values), f'{trend} {abs(change):.1f}pp', 
           fontsize=12, fontweight='bold', ha='center', 
           bbox=dict(boxstyle='round', facecolor=colors[idx], alpha=0.3))

ax.set_xlabel('Year', fontsize=15, fontweight='bold')
ax.set_ylabel('Self-Reliance (%)', fontsize=15, fontweight='bold')
ax.set_title('Self-Reliance Trajectory Analysis (2017→2022)\nDC: 0% (No Agricultural Production) | MD: Declining | VA: Stable', 
            fontsize=16, fontweight='bold', pad=20)
ax.set_xticks(years)
ax.set_ylim(-5, 75)
ax.legend(fontsize=12, loc='upper right')
ax.grid(True, alpha=0.3)

# Add zones
ax.axhspan(0, 30, alpha=0.1, color='red', label='High Import Dependency')
ax.axhspan(30, 50, alpha=0.1, color='yellow', label='Moderate Dependency')
ax.axhspan(50, 100, alpha=0.1, color='green', label='Self-Reliant')

# Add annotations
ax.text(2017.2, 5, 'DC: Urban distribution hub\n(No agricultural production)', 
       fontsize=10, style='italic', bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.7))

plt.tight_layout()
plt.savefig('new_visualizations/6_self_reliance_trajectory.png', dpi=300, bbox_inches='tight')
plt.close()

# ============================================================================
# VISUALIZATION 7: Consumption Composition Stacked Bar
# ============================================================================
print("7. Creating consumption composition analysis...")

fig, ax = plt.subplots(figsize=(14, 8))

zones = df['Zone'].tolist()
x = np.arange(len(zones))
width = 0.35

# 2017 Stacked bars
imports_2017 = df['Imports 2017'].tolist()
selfloop_2017 = df['Self Loop 2017'].tolist()

# 2022 Stacked bars
imports_2022 = df['Imports 2022'].tolist()
selfloop_2022 = df['Self Loop 2022'].tolist()

# Plot 2017
ax.bar(x - width/2, imports_2017, width, label='Imports 2017', color='#e74c3c', alpha=0.8, edgecolor='black', linewidth=2)
ax.bar(x - width/2, selfloop_2017, width, bottom=imports_2017, label='Self-Loop 2017', 
      color='#2ecc71', alpha=0.8, edgecolor='black', linewidth=2)

# Plot 2022
ax.bar(x + width/2, imports_2022, width, label='Imports 2022', color='#e74c3c', alpha=0.5, edgecolor='black', linewidth=2, hatch='//')
ax.bar(x + width/2, selfloop_2022, width, bottom=imports_2022, label='Self-Loop 2022', 
      color='#2ecc71', alpha=0.5, edgecolor='black', linewidth=2, hatch='//')

# Add total consumption labels
for i, zone in enumerate(zones):
    total_2017 = imports_2017[i] + selfloop_2017[i]
    total_2022 = imports_2022[i] + selfloop_2022[i]
    ax.text(i - width/2, total_2017, f'{total_2017:.0f}', ha='center', va='bottom', fontweight='bold', fontsize=11)
    ax.text(i + width/2, total_2022, f'{total_2022:.0f}', ha='center', va='bottom', fontweight='bold', fontsize=11)

ax.set_xlabel('Zone', fontsize=15, fontweight='bold')
ax.set_ylabel('Consumption (thousand tons)', fontsize=15, fontweight='bold')
ax.set_title('Consumption Composition: Imports vs Regional Production (2017 vs 2022)\nRed=Imports (International), Green=Self-Loop (Regional)', 
            fontsize=16, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(zones, fontsize=13, fontweight='bold')
ax.legend(fontsize=10, loc='upper left', ncol=2)
ax.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('new_visualizations/7_consumption_composition_stacked.png', dpi=300, bbox_inches='tight')
plt.close()

# ============================================================================
# VISUALIZATION 8: Regional Self-Sufficiency Index Dashboard
# ============================================================================
print("8. Creating self-sufficiency dashboard...")

fig = plt.figure(figsize=(16, 10))
gs = GridSpec(3, 3, figure=fig, hspace=0.4, wspace=0.3)

for idx, zone in enumerate(df['Zone']):
    row = df[df['Zone'] == zone].iloc[0]
    
    # Gauge chart for 2017
    ax1 = fig.add_subplot(gs[idx, 0])
    self_rel_2017 = row['Self Reliance 2017 (%)']
    
    theta = np.linspace(0, np.pi, 100)
    r = 1
    
    # Background arc
    ax1.plot(r * np.cos(theta), r * np.sin(theta), 'gray', linewidth=10, alpha=0.3)
    
    # Colored arc based on value
    theta_val = np.linspace(0, np.pi * (self_rel_2017/100), 100)
    color_gauge = '#e74c3c' if self_rel_2017 < 30 else '#f39c12' if self_rel_2017 < 50 else '#2ecc71'
    ax1.plot(r * np.cos(theta_val), r * np.sin(theta_val), color=color_gauge, linewidth=10)
    
    # Needle
    angle = np.pi * (self_rel_2017/100)
    ax1.arrow(0, 0, r*0.7*np.cos(angle), r*0.7*np.sin(angle), 
             head_width=0.1, head_length=0.1, fc='black', ec='black')
    
    ax.text(0, -0.3, f'{self_rel_2017:.1f}%', ha='center', va='top', 
            fontsize=17, fontweight='bold')
    ax.text(0, -0.5, f'{zone} 2017', ha='center', va='top', fontsize=12, fontweight='bold', style='italic')
    ax1.set_xlim(-1.3, 1.3)
    ax1.set_ylim(-0.6, 1.3)
    ax1.axis('off')
    
    # Gauge chart for 2022
    ax2 = fig.add_subplot(gs[idx, 1])
    self_rel_2022 = row['Self Reliance 2022 (%)']
    
    # Background arc
    ax2.plot(r * np.cos(theta), r * np.sin(theta), 'gray', linewidth=10, alpha=0.3)
    
    # Colored arc based on value
    theta_val = np.linspace(0, np.pi * (self_rel_2022/100), 100)
    color_gauge = '#e74c3c' if self_rel_2022 < 30 else '#f39c12' if self_rel_2022 < 50 else '#2ecc71'
    ax2.plot(r * np.cos(theta_val), r * np.sin(theta_val), color=color_gauge, linewidth=10)
    
    # Needle
    angle = np.pi * (self_rel_2022/100)
    ax2.arrow(0, 0, r*0.7*np.cos(angle), r*0.7*np.sin(angle),
             head_width=0.1, head_length=0.1, fc='black', ec='black')
    
    ax2.text(0, -0.3, f'{self_rel_2022:.1f}%', ha='center', va='top',
            fontsize=17, fontweight='bold')
    ax2.text(0, -0.5, f'{zone} 2022', ha='center', va='top', fontsize=12, fontweight='bold', style='italic')
    ax2.set_xlim(-1.3, 1.3)
    ax2.set_ylim(-0.6, 1.3)
    ax2.axis('off')
    
    # Key metrics table
    ax3 = fig.add_subplot(gs[idx, 2])
    ax3.axis('off')
    
    metrics_text = f"""
    {zone} Part Summary
    {'='*25}
    Consumption 2017: {row['Consumption 2017']:.0f}K tons
    Consumption 2022: {row['Consumption 2022']:.0f}K tons
    Change: {row['Consumption Growth (%)']:+.1f}%
    
    Self-Loop 2017: {row['Self Loop 2017']:.0f}K tons
    Self-Loop 2022: {row['Self Loop 2022']:.0f}K tons
    
    Import Dependency:
    2017: {(row['Imports 2017']/row['Consumption 2017']*100):.1f}%
    2022: {(row['Imports 2022']/row['Consumption 2022']*100):.1f}%
    """
    
    ax3.text(0.1, 0.5, metrics_text, fontsize=9, family='monospace',
            va='center', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

fig.suptitle('Regional Self-Sufficiency Dashboard (2017 vs 2022)\nGauge Charts: Red (<30%) | Yellow (30-50%) | Green (>50%)', 
            fontsize=16, fontweight='bold')
plt.savefig('new_visualizations/8_self_sufficiency_dashboard.png', dpi=300, bbox_inches='tight')
plt.close()

# ============================================================================
# VISUALIZATION 9: Comparative Radar Chart
# ============================================================================
print("9. Creating comparative radar chart...")

fig, axes = plt.subplots(1, 2, figsize=(16, 8), subplot_kw=dict(projection='polar'))

# Normalize metrics for radar chart (0-100 scale)
metrics_radar = ['Exports', 'Imports', 'Self Loop', 'Consumption', 'Self Reliance']

for ax, year in zip(axes, ['2017', '2022']):
    angles = np.linspace(0, 2 * np.pi, len(metrics_radar), endpoint=False).tolist()
    angles += angles[:1]
    
    for idx, zone in enumerate(df['Zone']):
        row = df[df['Zone'] == zone].iloc[0]
        
        # Get values and normalize
        export_norm = (row[f'Exports {year}'] / df[f'Exports {year}'].max()) * 100
        import_norm = (row[f'Imports {year}'] / df[f'Imports {year}'].max()) * 100
        selfloop_norm = (row[f'Self Loop {year}'] / df[f'Self Loop {year}'].max()) * 100 if df[f'Self Loop {year}'].max() > 0 else 0
        consumption_norm = (row[f'Consumption {year}'] / df[f'Consumption {year}'].max()) * 100
        selfrel = row[f'Self Reliance {year} (%)']
        
        values = [export_norm, import_norm, selfloop_norm, consumption_norm, selfrel]
        values += values[:1]
        
        ax.plot(angles, values, 'o-', linewidth=2, label=f'{zone} Part', color=colors[idx], alpha=0.7)
        ax.fill(angles, values, alpha=0.15, color=colors[idx])
    
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(metrics_radar, fontsize=12, fontweight='bold')
    ax.set_ylim(0, 100)
    ax.set_title(f'{year} Regional Profile\n(Normalized to 0-100 scale)', 
                fontsize=13, fontweight='bold', pad=20)
    ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1), fontsize=10)
    ax.grid(True)

fig.suptitle('Multi-Dimensional Regional Comparison\nRadar Chart: Larger Area = Greater Activity/Self-Reliance', 
            fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('new_visualizations/9_comparative_radar_chart.png', dpi=300, bbox_inches='tight')
plt.close()

# ============================================================================
# VISUALIZATION 10: DC Deep Dive - The Distribution Hub
# ============================================================================
print("10. Creating DC distribution hub analysis...")

fig = plt.figure(figsize=(16, 10))
gs = GridSpec(2, 2, figure=fig, hspace=0.3, wspace=0.3)

dc_row = df[df['Zone'] == 'DC'].iloc[0]

# Plot 1: DC Consumption Breakdown
ax1 = fig.add_subplot(gs[0, 0])
categories = ['Imports\n2017', 'Imports\n2022', 'Self-Loop\n2017', 'Self-Loop\n2022']
values = [dc_row['Imports 2017'], dc_row['Imports 2022'], 
         dc_row['Self Loop 2017'], dc_row['Self Loop 2022']]
colors_dc = ['#e74c3c', '#c0392b', '#95a5a6', '#7f8c8d']

bars = ax1.bar(categories, values, color=colors_dc, alpha=0.8, edgecolor='black', linewidth=2)
for bar, val in zip(bars, values):
    ax1.text(bar.get_x() + bar.get_width()/2., val,
           f'{val:.1f}', ha='center', va='bottom', fontweight='bold', fontsize=12)

ax1.set_ylabel('Thousand Tons', fontsize=13, fontweight='bold')
ax1.set_title('DC Agricultural Flows\n(Zero Regional Production)', fontsize=13, fontweight='bold')
ax1.grid(True, alpha=0.3, axis='y')

# Plot 2: DC vs MD vs VA Export Comparison
ax2 = fig.add_subplot(gs[0, 1])
zones_export = df['Zone'].tolist()
export_2017 = df['Exports 2017'].tolist()
export_2022 = df['Exports 2022'].tolist()

x_pos = np.arange(len(zones_export))
width = 0.35

ax2.bar(x_pos - width/2, export_2017, width, label='2017', color='#3498db', alpha=0.8, edgecolor='black', linewidth=2)
ax2.bar(x_pos + width/2, export_2022, width, label='2022', color='#2980b9', alpha=0.8, edgecolor='black', linewidth=2)

# Log scale to show DC's minimal exports
ax2.set_yscale('log')
ax2.set_ylabel('Exports (thousand tons, log scale)', fontsize=13, fontweight='bold')
ax2.set_xlabel('Zone', fontsize=13, fontweight='bold')
ax2.set_title('Export Volume Comparison\n(DC: Negligible Agricultural Exports)', fontsize=13, fontweight='bold')
ax2.set_xticks(x_pos)
ax2.set_xticklabels(zones_export, fontsize=12, fontweight='bold')
ax2.legend(fontsize=10)
ax2.grid(True, alpha=0.3, axis='y')

# Plot 3: DC Import Trend
ax3 = fig.add_subplot(gs[1, 0])
years_dc = [2017, 2022]
imports_dc = [dc_row['Imports 2017'], dc_row['Imports 2022']]
consumption_dc = [dc_row['Consumption 2017'], dc_row['Consumption 2022']]

ax3.plot(years_dc, imports_dc, marker='o', markersize=15, linewidth=4, 
        label='Imports', color='#e74c3c', alpha=0.8)
ax3.plot(years_dc, consumption_dc, marker='s', markersize=15, linewidth=4,
        label='Total Consumption', color='#9b59b6', alpha=0.8, linestyle='--')

for year, imp, cons in zip(years_dc, imports_dc, consumption_dc):
    ax3.text(year, imp, f'{imp:.1f}K', fontsize=12, fontweight='bold', ha='center', va='bottom')
    ax3.text(year, cons, f'{cons:.1f}K', fontsize=12, fontweight='bold', ha='center', va='top')

ax3.set_xlabel('Year', fontsize=13, fontweight='bold')
ax3.set_ylabel('Thousand Tons', fontsize=13, fontweight='bold')
ax3.set_title('DC: 100% Import Dependent\n(Imports = Consumption)', fontsize=13, fontweight='bold')
ax3.set_xticks(years_dc)
ax3.legend(fontsize=10)
ax3.grid(True, alpha=0.3)

# Add annotation
change_pct = ((dc_row['Imports 2022'] - dc_row['Imports 2017']) / dc_row['Imports 2017']) * 100
ax3.text(2019.5, np.mean(imports_dc), f'{change_pct:.1f}% decrease\nin import demand',
        ha='center', fontsize=10, style='italic',
        bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))

# Plot 4: DC Role Explanation
ax4 = fig.add_subplot(gs[1, 1])
ax4.axis('off')

explanation = """
DC METRO AGRICULTURAL PROFILE
═══════════════════════════════════════

URBAN CHARACTERISTICS:
• Zero agricultural production
• 100% import dependent
• Acts as distribution/logistics hub
• Serves dense urban population

KEY METRICS (2017 → 2022):
• Imports: 20.8 → 9.8 thousand tons (-52.8%)
• Exports: 0.96 → 1.03 thousand tons (+7.8%)
• Self-Loop: 0 → 0 thousand tons (N/A)
• Self-Reliance: 0% → 0% (unchanged)

INTERPRETATION:
The "self-loop" flows in raw data represent
warehouse/distribution activities, NOT actual
agricultural production. DC re-distributes
goods but produces nothing.

POLICY IMPLICATIONS:
• Total dependence on external supply chains
• Vulnerable to import disruptions
• High logistics/transportation costs
• Opportunity for urban agriculture initiatives
"""

ax4.text(0.1, 0.5, explanation, fontsize=10, family='monospace',
        va='center', bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.6))

fig.suptitle('Washington DC Deep Dive: The Distribution Hub\nUrban Core with Zero Agricultural Production', 
            fontsize=16, fontweight='bold')
plt.savefig('new_visualizations/10_dc_distribution_hub_analysis.png', dpi=300, bbox_inches='tight')
plt.close()

print("\n" + "="*80)
print("ALL 10 NEW VISUALIZATIONS GENERATED SUCCESSFULLY!")
print("="*80)
print("\nFiles saved in: new_visualizations/")
print("\nVisualization Summary:")
print("1. Self-Reliance Bubble Chart - Dynamic consumption vs self-reliance")
print("2. Trade Balance Heatmap - Exports vs imports by zone")
print("3. Import Dependency Ratio - International import reliance")
print("4. Regional Trade Network - Simplified flow visualization")
print("5. Growth Waterfall by Zone - Metric-by-metric changes")
print("6. Self-Reliance Trajectory - Trend analysis over time")
print("7. Consumption Composition - Imports vs regional production breakdown")
print("8. Self-Sufficiency Dashboard - Gauge charts with metrics")
print("9. Comparative Radar Chart - Multi-dimensional regional comparison")
print("10. DC Distribution Hub Analysis - Deep dive on urban dynamics")
print("="*80)
