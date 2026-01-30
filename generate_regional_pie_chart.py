"""
DMV Regional Self-Reliance Pie Chart
Creates a single pie chart showing the overall regional self-reliance
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

# Set style
plt.rcParams['font.weight'] = 'bold'
plt.rcParams['font.size'] = 11

# Define file paths
data_dir = os.path.dirname(os.path.abspath(__file__))
raw_data_dir = os.path.join(data_dir, 'Raw_Data')
analysis_file = os.path.join(raw_data_dir, 'FAF_Zone_Analysis.xlsx')

# Create output directory
viz_dir = os.path.join(data_dir, 'Final_Project_Outputs', 'Visualizations')
os.makedirs(viz_dir, exist_ok=True)

print("Reading data...")
analysis_df = pd.read_excel(analysis_file)

# Calculate total regional values
total_intra_regional = analysis_df['Self Loop'].sum()
total_imports = analysis_df['Imports'].sum()
total_consumption = total_intra_regional + total_imports
regional_self_reliance = (total_intra_regional / total_consumption) * 100

print(f"Total Consumption: {total_consumption:.1f} thousand tons")
print(f"Local Supply: {total_intra_regional:.1f} thousand tons")
print(f"External Imports: {total_imports:.1f} thousand tons")
print(f"Regional Self-Reliance: {regional_self_reliance:.1f}%")

# Create pie chart
print("\nGenerating pie chart...")
fig, ax = plt.subplots(figsize=(12, 10))

sizes = [total_intra_regional, total_imports]
labels = [f'Local/Intra-Regional\n{total_intra_regional:.1f} thousand tons\n({regional_self_reliance:.1f}%)',
          f'External/Imports\n{total_imports:.1f} thousand tons\n({100-regional_self_reliance:.1f}%)']
colors = ['#27AE60', '#E74C3C']
explode = (0.05, 0.05)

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

# Add summary text box
textstr = f'Regional Self-Reliance: {regional_self_reliance:.1f}%\n\nThe DMV region relies on local\nsupply for {regional_self_reliance:.1f}% of consumption'
props = dict(boxstyle='round', facecolor='wheat', alpha=0.8)
ax.text(-1.5, -1.3, textstr, fontsize=12, verticalalignment='top', bbox=props)

plt.tight_layout()
output_file = os.path.join(viz_dir, 'DMV_Regional_Self_Reliance_Pie.png')
plt.savefig(output_file, dpi=300, bbox_inches='tight')
plt.close()

print(f"\n✓ Pie chart saved to: {output_file}")
print("Done!")
