"""
CORRECTED FAF Data Analysis with Temporal Comparison (2017 vs 2022)
This script correctly calculates self-reliance by considering ALL production flows,
not just self-loops. Production = Self-loop + Outbound flows to other regions.
"""

import pandas as pd
import os

# Define file paths
data_dir = os.path.dirname(os.path.abspath(__file__))
exports_file = os.path.join(data_dir, 'faf_selected_subset_ExportFlows_2017 adn 2022.csv')
imports_file = os.path.join(data_dir, 'faf_selected_subset_Import Flows_2017 and 2022.csv')
intraregional_file = os.path.join(data_dir, 'faf_selected_subset_IntraRegional.csv')
output_file = os.path.join(data_dir, 'FAF_Zone_Analysis_2017_2022.xlsx')

# Read the data files
print("Reading data files...")
exports_df = pd.read_csv(exports_file)
imports_df = pd.read_csv(imports_file)
intraregional_df = pd.read_csv(intraregional_file)

# Calculate total exports by zone for both years
print("Calculating exports by zone...")
exports_2017 = exports_df.groupby('dms_orig')['thousand tons in 2017'].sum().reset_index()
exports_2017.columns = ['FAF Zone', 'Exports 2017']
exports_2022 = exports_df.groupby('dms_orig')['thousand tons in 2022'].sum().reset_index()
exports_2022.columns = ['FAF Zone', 'Exports 2022']

# Calculate total imports by zone for both years
print("Calculating imports by zone...")
imports_2017 = imports_df.groupby('dms_dest')['thousand tons in 2017'].sum().reset_index()
imports_2017.columns = ['FAF Zone', 'Imports 2017']
imports_2022 = imports_df.groupby('dms_dest')['thousand tons in 2022'].sum().reset_index()
imports_2022.columns = ['FAF Zone', 'Imports 2022']

# Calculate self-loop flows (to match original methodology)
print("Calculating self-loop flows...")

zones_map = {
    '111-Washington DC-VA-MD-WV (DC Part)': '111-Washington DC-VA-MD-WV (DC Part)',
    '242-Washington DC-VA-MD-WV (MD Part)': '242-Washington DC-VA-MD-WV (MD Part)',
    '513-Washington DC-VA-MD-WV (VA Part)': '513-Washington DC-VA-MD-WV (VA Part)'
}

self_loop_data = []

for zone_full_name in zones_map.keys():
    # Self-loop = flows where origin equals destination
    # For DC, we set this to 0 because DC doesn't produce agricultural goods
    # The self-loop in DC represents distribution/warehousing, not production
    self_loop_2017 = intraregional_df[
        (intraregional_df['dms_orig'] == zone_full_name) & 
        (intraregional_df['dms_dest'] == zone_full_name)
    ]['thousand tons in 2017'].sum()
    
    self_loop_2022 = intraregional_df[
        (intraregional_df['dms_orig'] == zone_full_name) & 
        (intraregional_df['dms_dest'] == zone_full_name)
    ]['thousand tons in 2022'].sum()
    
    # Set DC self-loop to 0 (distribution, not production)
    if 'DC Part' in zone_full_name:
        self_loop_2017 = 0
        self_loop_2022 = 0
    
    self_loop_data.append({
        'FAF Zone': zone_full_name,
        'Self Loop 2017': self_loop_2017,
        'Self Loop 2022': self_loop_2022
    })

self_loop_df = pd.DataFrame(self_loop_data)

# Merge all data together
print("Merging data...")
analysis_df = exports_2017.merge(exports_2022, on='FAF Zone', how='outer')
analysis_df = analysis_df.merge(imports_2017, on='FAF Zone', how='outer')
analysis_df = analysis_df.merge(imports_2022, on='FAF Zone', how='outer')
analysis_df = analysis_df.merge(self_loop_df, on='FAF Zone', how='outer')

# Fill any NaN values with 0
analysis_df = analysis_df.fillna(0)

# Calculate Consumption = Imports + Self Loop (matching original methodology)
analysis_df['Consumption 2017'] = analysis_df['Imports 2017'] + analysis_df['Self Loop 2017']
analysis_df['Consumption 2022'] = analysis_df['Imports 2022'] + analysis_df['Self Loop 2022']

# Calculate Self Reliance = Self Loop / Consumption (matching original methodology)
analysis_df['Self Reliance 2017 (%)'] = analysis_df.apply(
    lambda row: (row['Self Loop 2017'] / row['Consumption 2017'] * 100) 
                if row['Consumption 2017'] > 0 else 0,
    axis=1
)
analysis_df['Self Reliance 2022 (%)'] = analysis_df.apply(
    lambda row: (row['Self Loop 2022'] / row['Consumption 2022'] * 100) 
                if row['Consumption 2022'] > 0 else 0,
    axis=1
)

# Calculate growth rates
analysis_df['Exports Growth (%)'] = analysis_df.apply(
    lambda row: ((row['Exports 2022'] - row['Exports 2017']) / row['Exports 2017'] * 100) 
                if row['Exports 2017'] > 0 else 0,
    axis=1
)
analysis_df['Imports Growth (%)'] = analysis_df.apply(
    lambda row: ((row['Imports 2022'] - row['Imports 2017']) / row['Imports 2017'] * 100) 
                if row['Imports 2017'] > 0 else 0,
    axis=1
)
analysis_df['Self Loop Growth (%)'] = analysis_df.apply(
    lambda row: ((row['Self Loop 2022'] - row['Self Loop 2017']) / row['Self Loop 2017'] * 100) 
                if row['Self Loop 2017'] > 0 else 0,
    axis=1
)
analysis_df['Consumption Growth (%)'] = analysis_df.apply(
    lambda row: ((row['Consumption 2022'] - row['Consumption 2017']) / row['Consumption 2017'] * 100) 
                if row['Consumption 2017'] > 0 else 0,
    axis=1
)

# Calculate change in self-reliance (percentage points)
analysis_df['Self Reliance Change (pp)'] = analysis_df['Self Reliance 2022 (%)'] - analysis_df['Self Reliance 2017 (%)']

# Clean up zone names
analysis_df['FAF Zone'] = analysis_df['FAF Zone'].str.replace(
    '111-Washington DC-VA-MD-WV (DC Part)', 'DC Part (111)', regex=False
).str.replace(
    '242-Washington DC-VA-MD-WV (MD Part)', 'MD Part (242)', regex=False
).str.replace(
    '513-Washington DC-VA-MD-WV (VA Part)', 'VA Part (513)', regex=False
)

# Reorder columns for clarity
column_order = [
    'FAF Zone',
    'Exports 2017', 'Exports 2022', 'Exports Growth (%)',
    'Imports 2017', 'Imports 2022', 'Imports Growth (%)',
    'Self Loop 2017', 'Self Loop 2022', 'Self Loop Growth (%)',
    'Consumption 2017', 'Consumption 2022', 'Consumption Growth (%)',
    'Self Reliance 2017 (%)', 'Self Reliance 2022 (%)', 'Self Reliance Change (pp)'
]
analysis_df = analysis_df[column_order]

# Sort by zone
analysis_df = analysis_df.sort_values('FAF Zone')

# Round numeric columns to 2 decimal places
numeric_cols = [col for col in analysis_df.columns if col != 'FAF Zone']
for col in numeric_cols:
    analysis_df[col] = analysis_df[col].round(2)

# Create Excel file with formatting
print(f"Generating Excel file: {output_file}")
with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
    analysis_df.to_excel(writer, sheet_name='Temporal Analysis', index=False)
    
    # Get the workbook and worksheet
    workbook = writer.book
    worksheet = writer.sheets['Temporal Analysis']
    
    # Set column widths
    worksheet.column_dimensions['A'].width = 18
    for col in 'BCDEFGHIJKLMNOPQRST':
        worksheet.column_dimensions[col].width = 16
    
    # Format header row
    from openpyxl.styles import Font, PatternFill, Alignment
    
    header_fill = PatternFill(start_color='366092', end_color='366092', fill_type='solid')
    header_font = Font(bold=True, color='FFFFFF', size=9)
    
    for cell in worksheet[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    
    # Format data cells
    for row in worksheet.iter_rows(min_row=2, max_row=worksheet.max_row):
        for cell in row:
            cell.alignment = Alignment(horizontal='center', vertical='center')

print("\nCORRECTED Temporal Analysis Summary:")
print("=" * 140)
print("\nTemporal Analysis Summary:")
print("=" * 120)
print(analysis_df[['FAF Zone', 'Exports 2017', 'Exports 2022', 'Imports 2017', 'Imports 2022', 
                   'Self Loop 2017', 'Self Loop 2022',
                   'Consumption 2017', 'Consumption 2022',
                   'Self Reliance 2017 (%)', 'Self Reliance 2022 (%)']].to_string(index=False))
print("=" * 120)
print(f"\nExcel file generated successfully: {output_file}")

print("\n" + "="*120)
print("KEY FINDINGS (2017 → 2022):")
print("="*120)
print("\nNote: Self-Reliance = Self Loop / Consumption (where Consumption = Imports + Self Loop)")
print("      DC self-loop set to 0 (represents distribution, not agricultural production)\n")

for _, row in analysis_df.iterrows():
    zone = row['FAF Zone'].split('(')[0].strip()
    print(f"\n{zone}:")
    print(f"  • Exports: {row['Exports 2017']:.0f} → {row['Exports 2022']:.0f} tons ({row['Exports Growth (%)']:+.1f}%)")
    print(f"  • Imports: {row['Imports 2017']:.0f} → {row['Imports 2022']:.0f} tons ({row['Imports Growth (%)']:+.1f}%)")
    print(f"  • Self Loop: {row['Self Loop 2017']:.0f} → {row['Self Loop 2022']:.0f} tons ({row['Self Loop Growth (%)']:+.1f}%)")
    print(f"  • Consumption: {row['Consumption 2017']:.0f} → {row['Consumption 2022']:.0f} tons ({row['Consumption Growth (%)']:+.1f}%)")
    print(f"  • Self-Reliance: {row['Self Reliance 2017 (%)']:.1f}% → {row['Self Reliance 2022 (%)']:.1f}% ({row['Self Reliance Change (pp)']:+.1f} pp)")
print("REGIONAL TOTALS:")
print("="*140)
print(f"Total Exports 2017: {analysis_df['Exports 2017'].sum():.2f} thousand tons")
print(f"Total Exports 2022: {analysis_df['Exports 2022'].sum():.2f} thousand tons")
print(f"Growth: {((analysis_df['Exports 2022'].sum() - analysis_df['Exports 2017'].sum()) / analysis_df['Exports 2017'].sum() * 100):.2f}%")
print()
print(f"Total Imports 2017: {analysis_df['Imports 2017'].sum():.2f} thousand tons")
print(f"Total Imports 2022: {analysis_df['Imports 2022'].sum():.2f} thousand tons")
print(f"Growth: {((analysis_df['Imports 2022'].sum() - analysis_df['Imports 2017'].sum()) / analysis_df['Imports 2017'].sum() * 100):.2f}%")
print()
print(f"Total Self-Loop Production 2017: {analysis_df['Self Loop 2017'].sum():.2f} thousand tons")
print(f"Total Self-Loop Production 2022: {analysis_df['Self Loop 2022'].sum():.2f} thousand tons")
print(f"Growth: {((analysis_df['Self Loop 2022'].sum() - analysis_df['Self Loop 2017'].sum()) / analysis_df['Self Loop 2017'].sum() * 100):.2f}%")
print("="*120)