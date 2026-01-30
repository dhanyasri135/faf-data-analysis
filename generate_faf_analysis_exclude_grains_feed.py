"""
FAF Data Analysis - Generate Excel Report (Excluding Cereal Grains and Animal Feed)
This script processes FAF freight data and generates an analysis Excel file
with imports, exports, consumption, and self-reliance metrics by FAF zone.
This version EXCLUDES:
- 02-Cereal grains
- 04-Animal feed
"""

import pandas as pd
import os

# Define file paths
data_dir = os.path.dirname(os.path.abspath(__file__))
raw_data_dir = os.path.join(data_dir, 'Raw_Data')
exports_file = os.path.join(raw_data_dir, 'faf_selected_subset_Exports.csv')
imports_file = os.path.join(raw_data_dir, 'faf_selected_subset_Imports.csv')
intraregional_file = os.path.join(raw_data_dir, 'faf_selected_subset_IntraRegional.csv')

# Output to the new folder
output_dir = os.path.join(data_dir, 'Excluding_Grains_Feed', 'Data_Analysis')
os.makedirs(output_dir, exist_ok=True)
output_file = os.path.join(output_dir, 'FAF_Zone_Analysis_Excluding_Grains_Feed.xlsx')

# Categories to exclude
EXCLUDED_CATEGORIES = ['02-Cereal grains', '04-Animal feed']

# Read the data files
print("Reading data files...")
exports_df = pd.read_csv(exports_file)
imports_df = pd.read_csv(imports_file)
intraregional_df = pd.read_csv(intraregional_file)

# Filter out excluded categories
print(f"Excluding categories: {', '.join(EXCLUDED_CATEGORIES)}")
exports_df = exports_df[~exports_df['sctg2'].isin(EXCLUDED_CATEGORIES)]
imports_df = imports_df[~imports_df['sctg2'].isin(EXCLUDED_CATEGORIES)]
intraregional_df = intraregional_df[~intraregional_df['sctg2'].isin(EXCLUDED_CATEGORIES)]

print(f"Remaining records - Exports: {len(exports_df)}, Imports: {len(imports_df)}, Intraregional: {len(intraregional_df)}")

# Calculate total exports by zone
print("Calculating exports by zone...")
exports_by_zone = exports_df.groupby('dms_orig')['thousand tons in 2017'].sum().reset_index()
exports_by_zone.columns = ['FAF Zone', 'Exports']

# Calculate total imports by zone
print("Calculating imports by zone...")
imports_by_zone = imports_df.groupby('dms_dest')['thousand tons in 2017'].sum().reset_index()
imports_by_zone.columns = ['FAF Zone', 'Imports']

# Calculate self-loop (flows where origin = destination) by zone
print("Calculating self-loop flows...")
self_loop_df = intraregional_df[intraregional_df['dms_orig'] == intraregional_df['dms_dest']]
self_loop_by_zone = self_loop_df.groupby('dms_orig')['thousand tons in 2017'].sum().reset_index()
self_loop_by_zone.columns = ['FAF Zone', 'Self Loop']

# Merge all data together
print("Merging data...")
analysis_df = exports_by_zone.merge(imports_by_zone, on='FAF Zone', how='outer')
analysis_df = analysis_df.merge(self_loop_by_zone, on='FAF Zone', how='outer')

# Fill any NaN values with 0
analysis_df = analysis_df.fillna(0)

# Calculate Consumption = Imports + Self Loop
analysis_df['Consumption'] = analysis_df['Imports'] + analysis_df['Self Loop']

# Calculate Self Reliance = Self Loop / Consumption
# Avoid division by zero
analysis_df['Self Reliance'] = analysis_df.apply(
    lambda row: row['Self Loop'] / row['Consumption'] if row['Consumption'] > 0 else 0,
    axis=1
)

# Clean up zone names for better readability
analysis_df['FAF Zone'] = analysis_df['FAF Zone'].str.replace(
    '111-Washington DC-VA-MD-WV (DC Part)', 'DC Part (111)', regex=False
).str.replace(
    '242-Washington DC-VA-MD-WV (MD Part)', 'MD Part (242)', regex=False
).str.replace(
    '513-Washington DC-VA-MD-WV (VA Part)', 'VA Part (513)', regex=False
)

# Reorder columns
analysis_df = analysis_df[['FAF Zone', 'Imports', 'Exports', 'Self Loop', 'Consumption', 'Self Reliance']]

# Sort by FAF Zone code
analysis_df = analysis_df.sort_values('FAF Zone')

# Format Self Reliance as percentage for display
analysis_df_display = analysis_df.copy()
analysis_df_display['Self Reliance (%)'] = (analysis_df_display['Self Reliance'] * 100).round(2)
analysis_df_display = analysis_df_display.drop('Self Reliance', axis=1)

# Round numeric columns to 2 decimal places
numeric_cols = ['Imports', 'Exports', 'Self Loop', 'Consumption']
for col in numeric_cols:
    analysis_df_display[col] = analysis_df_display[col].round(2)

# Create Excel file with formatting
print(f"Generating Excel file: {output_file}")
with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
    analysis_df_display.to_excel(writer, sheet_name='FAF Zone Analysis', index=False)
    
    # Get the workbook and worksheet
    workbook = writer.book
    worksheet = writer.sheets['FAF Zone Analysis']
    
    # Set column widths
    worksheet.column_dimensions['A'].width = 20
    worksheet.column_dimensions['B'].width = 15
    worksheet.column_dimensions['C'].width = 15
    worksheet.column_dimensions['D'].width = 15
    worksheet.column_dimensions['E'].width = 15
    worksheet.column_dimensions['F'].width = 18
    
    # Format header row
    from openpyxl.styles import Font, PatternFill, Alignment
    
    header_fill = PatternFill(start_color='366092', end_color='366092', fill_type='solid')
    header_font = Font(bold=True, color='FFFFFF', size=11)
    
    for cell in worksheet[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # Format data cells
    for row in worksheet.iter_rows(min_row=2, max_row=worksheet.max_row):
        for cell in row:
            cell.alignment = Alignment(horizontal='center', vertical='center')

print("\n" + "=" * 80)
print("ANALYSIS SUMMARY (Excluding Cereal Grains and Animal Feed)")
print("=" * 80)
print(analysis_df_display.to_string(index=False))
print("=" * 80)
print(f"\nExcel file generated successfully: {output_file}")
print("\nKey Metrics:")
print(f"- Total Regional Exports: {analysis_df['Exports'].sum():.2f} thousand tons")
print(f"- Total Regional Imports: {analysis_df['Imports'].sum():.2f} thousand tons")
print(f"- Total Self-Loop Production: {analysis_df['Self Loop'].sum():.2f} thousand tons")
print(f"- Total Regional Consumption: {analysis_df['Consumption'].sum():.2f} thousand tons")
print(f"- Average Self Reliance: {(analysis_df['Self Reliance'].mean() * 100):.2f}%")
print(f"- Regional Self Reliance: {(analysis_df['Self Loop'].sum() / analysis_df['Consumption'].sum() * 100):.2f}%")
