# FAF Analysis - Excluding Cereal Grains and Animal Feed

## Overview
This folder contains all analysis results and visualizations generated **without** the following FAF commodity categories:
- **02-Cereal grains**
- **04-Animal feed**

## Purpose
These categories were excluded to provide a clearer picture of regional self-reliance for other commodity types, as cereal grains and animal feed may have different trade patterns compared to other goods.

## Key Findings (2017 Data)

### Regional Self-Reliance Metrics
- **Total Regional Consumption:** 958.30 thousand tons
- **Total Intra-Regional Supply:** 484.80 thousand tons
- **Total External Imports:** 473.50 thousand tons
- **Regional Self-Reliance:** **50.59%**

This means that when excluding cereal grains and animal feed:
- The DMV region supplies approximately **50.59%** of its consumption locally
- The remaining **49.41%** is imported from external sources

### Zone-Level Self-Reliance

| FAF Zone | Imports | Exports | Self Loop | Consumption | Self Reliance (%) |
|----------|---------|---------|-----------|-------------|-------------------|
| DC Part (111) | 17.18 | 0.81 | 40.76 | 57.94 | **70.35%** |
| MD Part (242) | 198.19 | 50.19 | 246.07 | 444.27 | **55.39%** |
| VA Part (513) | 258.13 | 1,219.07 | 197.97 | 456.10 | **43.41%** |

### Average Self-Reliance
- **Average Self-Reliance across the three zones:** 56.38%

### Trade Balance
- **Total Regional Exports:** 1,270.07 thousand tons
- **Total Regional Imports:** 473.50 thousand tons
- **Net Trade Balance:** +796.57 thousand tons (surplus)

The region is a **net exporter** of commodities (excluding cereal grains and animal feed), particularly from Virginia.

## Contents

### Data_Analysis/
Contains the Excel analysis file with detailed metrics:
- `FAF_Zone_Analysis_Excluding_Grains_Feed.xlsx` - Complete analysis spreadsheet

### Visualizations/
Contains 10 comprehensive visualizations:

1. **01_imports_vs_exports_2017_excl_grains_feed.png**
   - Trade flow comparison for 2017

2. **02_self_reliance_excl_grains_feed.png**
   - Regional self-sufficiency analysis by zone

3. **03_consumption_breakdown_excl_grains_feed.png**
   - Breakdown of consumption sources (local vs external)

4. **04_export_by_commodity_excl_grains_feed.png**
   - Top 10 export commodities from DMV region

5. **05_import_by_commodity_excl_grains_feed.png**
   - Top 10 import commodities to DMV region

6. **06_flow_matrix_heatmap_excl_grains_feed.png**
   - Intra-regional freight flows between DC, MD, and VA

7. **07_temporal_comparison_2017_2022_excl_grains_feed.png**
   - Comparison of trade flows between 2017 and 2022

8. **08_regional_self_reliance_pie_excl_grains_feed.png**
   - DMV regional self-reliance pie chart

9. **09_trade_balance_heatmap_excl_grains_feed.png**
   - Trade balance analysis for 2017 vs 2022

10. **10_comprehensive_dashboard_excl_grains_feed.png**
    - Complete overview dashboard with all key metrics

## Comparison with Full Dataset

### Impact of Excluding Cereal Grains and Animal Feed
When these categories are excluded:
- The regional self-reliance changes from the original analysis
- Trade patterns become more focused on other commodity types
- Virginia's role as a major exporter becomes more prominent

### Methodology
The analysis follows the same methodology as the original FAF analysis:
- **Self-Reliance** = (Intra-Regional Supply / Total Consumption) × 100%
- **Consumption** = Imports + Intra-Regional Supply
- **Trade Balance** = Exports - Imports

## Generated Files

### Analysis Scripts (in root folder)
- `generate_faf_analysis_exclude_grains_feed.py` - Analysis script
- `generate_visualizations_exclude_grains_feed.py` - Visualization script

### Output Files
All output files are organized in this folder:
- Excel analysis: `Data_Analysis/FAF_Zone_Analysis_Excluding_Grains_Feed.xlsx`
- Visualizations: `Visualizations/` directory (10 PNG files)

## Notes
- All data is for 2017 unless otherwise specified
- Values are in thousand tons
- The temporal analysis (2017 vs 2022) uses available temporal data
- Self-loop flows represent freight that originates and terminates within the same zone

## Date Generated
January 20, 2026
