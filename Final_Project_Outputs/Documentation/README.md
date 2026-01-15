# FAF Data - Washington DC-VA-MD-WV Metropolitan Area Agricultural Freight Analysis

## Overview

This dataset contains freight analysis data from the **Freight Analysis Framework (FAF)**, focusing on agricultural commodity flows in the Washington DC-Virginia-Maryland-West Virginia metropolitan area for **2017 and 2022**. The data is measured in **thousand tons** and provides insights into international trade (exports/imports), domestic freight movements, and temporal trends showing how freight patterns evolved over the 5-year period.

## Data Source

The Freight Analysis Framework (FAF) is produced by the Federal Highway Administration (FHWA) and the Bureau of Transportation Statistics (BTS). It integrates data from multiple sources to estimate commodity flows and related freight transportation activities among states, regions, and major metropolitan areas.

## Geographic Coverage

The dataset covers three distinct metropolitan statistical areas (DMS) within the Washington DC-VA-MD-WV region:

- **111** - Washington DC-VA-MD-WV (DC Part)
- **242** - Washington DC-VA-MD-WV (MD Part)  
- **513** - Washington DC-VA-MD-WV (VA Part)

## Commodity Categories (SCTG2)

The data focuses exclusively on **agricultural products** using the Standard Classification of Transported Goods (SCTG) system, Level 2:

| Code | Description |
|------|-------------|
| 01 | Live animals/fish |
| 02 | Cereal grains |
| 03 | Other agricultural products |
| 04 | Animal feed |
| 05 | Meat/seafood |
| 06 | Milled grain products |

## File Structure

### Root Directory Files

#### Single-Year Data (2017 only)

**`faf_selected_subset_Exports.csv`**
- International exports from the DC-VA-MD region (2017 only)
- 18 data rows (3 regions × 6 commodity types)

**`faf_selected_subset_Imports.csv`**
- International imports to the DC-VA-MD region (2017 only)
- 18 data rows (3 regions × 6 commodity types)

#### Temporal Data (2017 and 2022)

**`faf_selected_subset_ExportFlows_2017 adn 2022.csv`**
- **Purpose**: International exports with temporal comparison
- **Columns**:
  - `dms_orig`: Origin DMS code (111, 242, or 513)
  - `sctg2`: Commodity code (01-06)
  - `thousand tons in 2017`: Export volume in 2017
  - `thousand tons in 2022`: Export volume in 2022
- **Records**: 18 data rows (3 regions × 6 commodity types)
- **Key Insights**: 
  - Virginia exports declined 35% (1,550 → 1,008K tons)
  - Regional exports down 33.6% overall
  - Major decline in "Other ag products" and "Animal feed"

**`faf_selected_subset_Import Flows_2017 and 2022.csv`**
- **Purpose**: International imports with temporal comparison
- **Columns**:
  - `dms_dest`: Destination DMS code (111, 242, or 513)
  - `sctg2`: Commodity code (01-06)
  - `thousand tons in 2017`: Import volume in 2017
  - `thousand tons in 2022`: Import volume in 2022
- **Records**: 18 data rows (3 regions × 6 commodity types)
- **Key Insights**:
  - Maryland imports increased 30.4% (279 → 363K tons)
  - DC imports decreased 52.8% (21 → 10K tons)
  - Regional imports up 8.9% overall

#### `faf_selected_subset_IntraRegional.csv`
- **Purpose**: Domestic freight flows within the Washington DC-VA-MD metropolitan region
- **Columns**:
  - `dms_orig`: Origin DMS code (111, 242, or 513)
### Self Loop Directories

#### `Self Loop/` Directory (2017 only)
Contains single-year intra-regional freight flows for 2017 only.

#### `SelfLoop_2017 and 2022/` Directory (Temporal data)
Contains temporal comparison of self-loop flows with both 2017 and 2022 data.
- **Records**: 30 data rows covering all intra-metropolitan freight movements
- **Flow Types**:
  - **Inter-regional**: Freight moving between different parts of the metro area
    - MD → DC (4 flows)
    - MD → VA (5 flows)
    - VA → DC (5 flows)
    - VA → MD (6 flows)
  - **Self-loop**: Freight moving within the same DMS area
    - DC → DC (Not present, likely due to minimal activity)
    - MD → MD (5 flows)
    - VA → VA (5 flows)
- **Key Insights**: 
  - Virginia (513) is the primary supplier to both DC and Maryland
  - Maryland supplies significant volumes to DC and Virginia
  - Animal feed (04) shows the highest self-loop volume in Virginia (412.7 thousand tons)
  - No DC-origin flows are present (DC does not produce significant agricultural commodities for distribution)

### Self Loop Directory

The `Self Loop/` directory contains intra-regional freight flows (where origin and destination are the same DMS area), representing local/regional distribution within each part of the metropolitan area.

#### DC Files
- **`faf_selected_subset_DC_Total Flows.csv`**: Complete intra-DC flows (all commodity sources)
  - 6 records covering commodities 01-06
  
- **`faf_selected_subset_DC_Domestic Flows.csv`**: Domestic-only intra-DC flows
  - 4 records (excludes international portions)
  - Commodities: 03-06 only

#### MD Files  
- **`faf_selected_subset_MD_Total Flows.csv`**: Complete intra-MD flows
  - 5 records covering commodities 02-06
  
- **`faf_selected_subset_MD_Domestic Flows.csv`**: Domestic-only intra-MD flows
  - Same as total flows (5 records)
  - Commodities: 02-06

#### VA Files
- **`faf_selected_subset_VA_Total Flows.csv`**: Complete intra-VA flows
  - 6 records covering commodities 01-06
  
- **`faf_selected_subset_VA_Domestic Flows.csv`**: Domestic-only intra-VA flows
  - 5 records (excludes cereal grains which has 0 domestic flow)
  - Commodities: 01, 03-06

## Data Characteristics

### Column Definitions

- **dms_orig**: DMS (Domestic Market Area) code for the origin location
### Key Observations

#### Volume Distribution (2017 baseline)
- Virginia (513) shows the highest agricultural export volumes
- DC (111) has minimal freight activity due to its small geographic size
- Maryland (242) serves as a significant import gateway

#### Temporal Trends (2017 → 2022)

**Major Changes:**
1. **Exports declined significantly** (-33.6% regional total)
   - Virginia: -35.0% (1,550 → 1,008K tons)
   - Maryland: -9.9% (87 → 79K tons)
   - DC: +7.8% (1 → 1K tons) - minimal absolute change

2. **Imports showed mixed patterns** (+8.9% regional total)
   - Maryland: +30.4% (279 → 363K tons) - major increase
   - DC: -52.8% (21 → 10K tons)
   - Virginia: -7.0% (297 → 276K tons)

3. **Self-reliance shifted**:
   - DC improved: 88.0% → 93.5% (+5.5 pp)
   - Maryland declined: 49.3% → 40.3% (-9.1 pp) - becoming more import-dependent
   - Virginia stable: 67.3% → 68.0% (+0.7 pp)

4. **Consumption trends**:
   - Maryland consumption increased 10.6% (growing demand)
   - DC and Virginia consumption both declined
   - Self-loop production declined across all zones

#### Regional Flow Patterns
- **Virginia remains the regional hub** despite export declines
- **Maryland-to-DC corridor** continues as significant supply route
- **DC produces nothing** - no DC-origin flows in the dataset
- **Virginia and Maryland** both show substantial self-loop flows

#### Commodity Patterns
- Animal feed (04) shows particularly high self-loop volumes in Virginia
- "Other agricultural products" (03) dominate most flow categories
- Live animals/fish (01) and cereal grains (02) show minimal volumes in DC
- Dramatic declines in animal feed exports from VA (303 → 45K tons, -85.3%)
   - Animal feed (04) shows particularly high self-loop volumes in Virginia (412.7 thousand tons)
   - Other agricultural products (03) dominate most flow categories
   - Live animals/fish (01) and cereal grains (02) show minimal volumes in DC
   - Virginia supplies the most diverse range of commodities to other parts of the metro area

## Use Cases

This dataset can be used for:

- **Transportation Planning**: Understanding agricultural freight demand in the region and between metro sub-regions
**`generate_faf_analysis.py`**
- Processes 2017 single-year FAF data
- Output: `FAF_Zone_Analysis.xlsx`
- Metrics: Imports, Exports, Self Loop, Consumption, Self Reliance (2017 only)

**`generate_temporal_analysis.py`** ⭐ NEW
- Processes temporal FAF data comparing 2017 and 2022
- Output: `FAF_Zone_Analysis_2017_2022.xlsx`
- Metrics: All core metrics for both years plus growth rates and changes
- Calculates: Growth percentages, self-reliance changes, trend analysis

**`generate_visualizations.py`**
- Creates original 9 publication-ready visualizations (2017 data)
- Output directory: `visualizations/`
- Includes bar charts, heatmaps, network diagrams, and dashboards

**`generate_temporal_visualizations.py`** ⭐ NEW
- Creates temporal comparison visualizations (2017 vs 2022)
**`FAF_Zone_Analysis.xlsx`**
- Single-year analysis (2017 only)
- Legacy file for baseline analysis

**`FAF_Zone_Analysis_2017_2022.xlsx`** ⭐ NEW
- Comprehensive temporal analysis comparing 2017 and 2022
1. `01_imports_vs_exports.png` - **UPDATED** - 2017 vs 2022 side-by-side comparison
2. `02_self_reliance.png` - **UPDATED** - Temporal comparison with change indicators
3. `03_consumption_breakdown.png` - **UPDATED** - 2017 vs 2022 consumption sources

**`visualizations/` directory** contains (updated with temporal comparisons): dependency networks
- Zero values indicate negligible or no recorded freight movement
- Self-loop flows represent movements within the same DMS area (intra-regional)
- Some commodity categories may be absent from certain DMS areas, indicating no significant activity

## Research Context

This data appears to be part of database research conducted at The George Washington University, focusing on freight transportation patterns in the National Capital Region's agricultural sector.

## Analysis Tools and Outputs

### Python Scripts

**`generate_faf_analysis.py`**
- Processes all FAF data files to generate comprehensive zone-level analysis
- Output: `FAF_Zone_Analysis.xlsx`
- Metrics calculated: Imports, Exports, Self Loop, Consumption, Self Reliance
- Automatically aggregates data across all commodity types

**`generate_visualizations.py`**
- Creates 9 publication-ready visualizations from the FAF data
7. `07_trade_balance.png` - **UPDATED** - Trade balance comparison 2017 vs 2022
- Includes bar charts, heatmaps, network diagrams, and comprehensive dashboards
9. `09_network_flow_diagram.png` - Visual network showing directional flows between zones
10. `18_growth_rate_analysis.png` - **NEW** - 4-panel growth rate comparison (exports, imports, self-loop, consumption)
11. `19_commodity_temporal_comparison.png` - **NEW** - Commodity-level trends across both years

### Generated Files

```powershell
# Generate single-year analysis (2017 only)
python generate_faf_analysis.py

# Generate temporal analysis (2017 vs 2022) - RECOMMENDED
python generate_temporal_analysis.py

# Generate original visualizations (2017 only)
python generate_visualizations.py

# Generate temporal visualizations (2017 vs 2022) - RECOMMENDED
python generate_temporal_visualizations.py

# Generate advanced visualizations
python generate_advanced_visualizations.py
````01_imports_vs_exports.png` - Side-by-side comparison of international trade flows
2. `02_self_reliance.png` - Regional self-sufficiency percentages
3. `03_consumption_breakdown.png` - Stacked bar chart showing local vs external consumption sources
4. `04_export_by_commodity.png` - Commodity-level export composition by zone
5. `05_import_by_commodity.png` - Commodity-level import composition by zone
6. `06_flow_matrix_heatmap.png` - Heatmap showing all intraregional freight movements
7. `07_trade_balance.png` - Net trade position (exports minus imports)
8. `08_comprehensive_dashboard.png` - Multi-panel overview combining key metrics
9. `09_network_flow_diagram.png` - Visual network showing directional flows between zones

## Quick Start

### Running the Analysis

```powershell
# Generate the Excel analysis file
python generate_faf_analysis.py

# Generate all visualizations
python generate_visualizations.py
```

---

## Key Temporal Findings (2017 → 2022)

### Trade Shifts
- **Regional exports declined 33.6%** - primarily driven by Virginia's 35% drop
- **Regional imports increased 8.9%** - Maryland increased imports significantly (+30%)
- **Trade balance shifted** - region became more import-dependent

### Self-Reliance Changes
- **DC improved** (+5.5 pp) but from minimal production base
- **Maryland declined** (-9.1 pp) - becoming more dependent on external sources
- **Virginia stable** (+0.7 pp) - maintained strong self-sufficiency despite lower exports

### Commodity-Specific Trends
- **Animal feed** exports collapsed in Virginia (-85.3%)
- **"Other ag products"** declined across all zones
- **Meat/seafood** showed mixed patterns with some increases in imports

### Policy Implications
- Growing import dependency in Maryland raises food security concerns
- Virginia's declining export capacity may indicate structural changes in agricultural production
- Regional supply chains remain heavily dependent on Virginia despite declines

---

**Data Years**: 2017 and 2022  
**Last Updated**: November 2025  
**Units**: Thousand Tons
matplotlib
seaborn
numpy
```

## References

For more information about the Freight Analysis Framework:
- FHWA FAF Website: https://ops.fhwa.dot.gov/freight/freight_analysis/faf/
- FAF5 User Guide and Technical Documentation

---

**Data Year**: 2017  
**Last Updated**: October 2025  
**Units**: Thousand Tons
