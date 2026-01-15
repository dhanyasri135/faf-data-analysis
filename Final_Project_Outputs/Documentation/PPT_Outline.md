# FAF Data Analysis: Washington DC-VA-MD Agricultural Freight Flows
## 12-Slide PowerPoint Presentation Outline

---

## Slide 1: Title Slide
**Title:** Agricultural Freight Flow Analysis: Washington DC-VA-MD Metropolitan Region  
**Subtitle:** Temporal Analysis 2017-2022 | Freight Analysis Framework (FAF)  
**Content:**
- Project overview
- Data source: FHWA Freight Analysis Framework
- Focus: Agricultural commodity flows and temporal trends in the National Capital Region
- Comparative analysis: 2017 baseline vs 2022 current state

**Visual:** None (Title slide with professional background)

---

## Slide 2: Introduction & Context
**Title:** Understanding Regional Agricultural Freight Patterns

**Content:**
- **Geographic Scope:** 
  - Three distinct metro areas: DC Part (111), MD Part (242), VA Part (513)
- **Data Coverage:**
  - 6 agricultural commodity categories (SCTG2 codes 01-06)
  - International trade (exports/imports) and intraregional flows
  - Measured in thousand tons (2017)
- **Research Objective:**
  - Analyze trade dependencies and self-reliance
  - Understand supply chain dynamics
  - Identify key freight corridors

**Visual:** None (Text and bullet points only)

---

## Slide 3: Regional Trade Overview
**Title:** International Trade Flows: Who Imports, Who Exports?

**Key Points:**
- Virginia dominates agricultural exports (1,550K tons)
- Maryland shows balanced trade activity
- DC has minimal export capacity (<1K tons)
- All regions rely on international imports

**Data Highlights:**
- VA exports 94.6% of total regional exports
- MD and VA are net exporters (trade surplus)
- DC is a net importer (trade deficit)

**Visual:** `01_imports_vs_exports.png`

---
## Slide 4: Self-Reliance Analysis (2017 Baseline)
**Title:** Regional Agricultural Self-Sufficiency - 2017 Baseline

**Key Points:**
- **Virginia:** 67.3% self-reliant (highest)
- **Maryland:** 49.3% self-reliant (moderate)
- **DC:** 0% self-reliant (100% import dependent)

**Critical Insight - DC Correction:**
- DC shows zero self-loop production (corrected from raw data)
- Self-loop flows in DC represent warehousing/distribution, NOT agricultural production
- DC is an urban distribution hub with no farming activity

**Insights:**
- VA produces most of what it consumes locally
- MD shows balanced dependency on external sources
- Regional average self-reliance: 38.9%

**Visual:** `02_self_reliance.png`
**Visual:** `02_self_reliance.png`

---

## Slide 5: Consumption Sources Breakdown
**Title:** Where Does Consumption Come From?

**Key Points:**
- Local production vs external imports for each zone
- Total consumption: DC (20.8K), MD (550.3K), VA (907.3K)
- Self-loop production represents local agricultural activity

**Insights:**
- VA's large self-loop (610.7K tons) indicates robust local production
- MD balances local production (271.5K) with imports (278.7K)
- DC entirely dependent on imports and inter-regional flows

**Visual:** `03_consumption_breakdown.png`

---

## Slide 6: Intraregional Flow Patterns
**Title:** How Agricultural Goods Move Within the Metro Region

**Key Points:**
- Heatmap shows origin-destination freight volumes
- Diagonal values = self-loop (internal production/consumption)
- Off-diagonal values = inter-regional trade

**Flow Insights:**
- **VA → MD:** 176.9K tons (largest inter-regional flow)
- **MD → DC:** 50.3K tons (second largest)
- **VA → DC:** 36.1K tons
- Self-loops dominate for VA and MD

**Visual:** `15_detailed_flow_matrix.png`

---

## Slide 7: Trade Balance by Zone
**Title:** Net Trade Position: Surplus or Deficit?

**Key Points:**
- Trade Balance = Exports - Imports
- **VA:** +1,253.4K tons (massive surplus - regional supplier)
- **MD:** -191.5K tons (moderate deficit)
- **DC:** -19.9K tons (small deficit, minimal activity)

**Insights:**
- Virginia is the agricultural engine of the region
- Maryland imports to meet demand despite local production
- DC relies entirely on regional and international supply chains

**Visual:** `07_trade_balance.png`

---

## Slide 8: Commodity-Level Analysis
**Title:** What Agricultural Products Drive Freight Flows?

**Key Points:**
- Top commodities by volume:
  1. Other agricultural products (03)
  2. Animal feed (04)
  3. Meat/seafood (05)
- VA dominates exports across all commodity types
- Commodity diversity varies by zone

**Insights:**
- "Other ag products" and "Animal feed" account for majority of flows
- Live animals/fish and cereal grains show minimal activity in DC
- Each zone has different commodity specializations

## Slide 9: Multi-Metric Comparison
**Title:** Comprehensive Regional Profile Comparison

**Key Points:**
- Six key metrics visualized on radar chart:
  - International exports and imports
  - Self-loop production
  - Outbound and inbound inter-regional flows
  - Total freight activity

**Insights:**
- VA shows strength across all metrics (dominant profile)
- MD shows balanced but moderate activity
- DC minimal across all dimensions except imports
- Clear hierarchy: VA > MD > DC in agricultural freight

**Visual:** `16_comparative_radar.png`

---

## Slide 10: Temporal Analysis Overview (2017→2022)
**Title:** How Agricultural Freight Patterns Changed Over Five Years

**Key Points:**
- Major trends across all three zones:
  - **Exports:** Down 33.6% regionally (VA decline drives this)
  - **Imports:** Up 8.9% regionally (MD surge compensates for others)
  - **Self-Loop:** Down 5.7% regionally (production decline)
  - **Consumption:** Mixed patterns by zone

**Zone-Specific Highlights:**
- **DC:** Imports dropped 52.8% (9.8K tons in 2022)
- **MD:** Imports surged 30.4% (363.4K tons in 2022)
- **VA:** Exports collapsed 35.0% (1,008K tons in 2022)

**Insight:** Regional agricultural economy is contracting, with shifting patterns of demand and supply

**Visual:** `new_visualizations/6_self_reliance_trajectory.png`

---

## Slide 11: Self-Reliance Dynamics & Import Dependency
**Title:** Changing Self-Sufficiency Patterns (2017→2022)

**Key Findings:**
- **DC:** Remains 0% self-reliant (unchanged)
  - 100% import dependent in both years
---

## Additional Notes:

### New Visualizations Added (Temporal Analysis):
- `new_visualizations/1_self_reliance_bubble_chart.png` - Dynamic consumption vs self-reliance with temporal transitions
- `new_visualizations/2_trade_balance_heatmap.png` - Side-by-side 2017 vs 2022 comparison
- `new_visualizations/3_import_dependency_ratio.png` - Highlights DC's 100% dependency
- `new_visualizations/5_growth_waterfall_by_zone.png` - Zone-specific metric changes
- `new_visualizations/6_self_reliance_trajectory.png` - Trend lines showing 2017→2022 changes
- `new_visualizations/7_consumption_composition_stacked.png` - Imports vs self-loop breakdown
- `new_visualizations/8_self_sufficiency_dashboard.png` - Gauge charts with comprehensive metrics
- `new_visualizations/9_comparative_radar_chart.png` - Multi-dimensional temporal comparison
- `new_visualizations/10_dc_distribution_hub_analysis.png` - Deep dive on DC's unique urban role

### Excluded Visualizations (available but not used in PPT):
- `04_export_by_commodity.png` - Too detailed for overview presentation
- `05_import_by_commodity.png` - Too detailed for overview presentation
- `06_flow_matrix_heatmap.png` - Replaced by more detailed version (#15)
- `11_commodity_market_share.png` - Too granular for main narrative
- `17_commodity_flow_matrix.png` - Too data-heavy for slide format
- `new_visualizations/4_regional_trade_network.png` - Simplified network (consider as backup)

### Presentation Flow (Updated):
1. **Setup (Slides 1-2):** Context and objectives
2. **2017 Baseline Analysis (Slides 3-6):** Trade flows, self-reliance, consumption patterns
3. **Comparative Analysis (Slides 7-9):** Trade balance, commodities, multi-metric comparison
4. **Temporal Dynamics (Slides 10-11):** 2017→2022 changes, self-reliance trends, import dependency
5. **Synthesis (Slide 12):** Conclusions and strategic policy recommendations

### Critical Data Corrections:
- **DC Self-Loop = 0:** Raw data shows 153K tons of DC→DC flows, but these represent warehousing/distribution activity, NOT agricultural production. Analysis correctly sets DC self-loop to 0 for self-reliance calculations.
- **Self-Reliance Formula:** Self-Loop / (Imports + Self-Loop) × 100%
- **DC Import Dependency:** 100% in both 2017 and 2022 (unchanged)

### Design Recommendations:
- Use consistent color scheme: DC (Red), MD (Blue), VA (Green)
- Keep text minimal, let visualizations tell the story
- Add data callouts on charts for emphasis
- Highlight temporal changes with arrows and growth percentages
- Use gauge charts and dashboards for impact
- Include FAF logo and GWU branding if applicable
- Estimated presentation time: 20-25 minutes (expanded for temporal analysis)

### Key Messages to Emphasize:
1. DC's 0% self-reliance is factually correct (urban, no farming)
2. Maryland's declining self-sufficiency is the biggest concern
3. Virginia's export collapse needs investigation
4. Regional food security depends on understanding these shifts

## Slide 12: Conclusions & Strategic Insights
**Title:** Key Takeaways for Regional Freight Planning

**Key Findings:**

1. **Virginia remains the regional agricultural powerhouse**
   - Stable 68% self-reliance despite 35% export decline
   - Critical supplier to MD and DC
   - Production challenges warrant investigation (export collapse)

2. **Maryland's increasing import dependency is concerning**
   - Self-reliance fell from 49% to 40% (9pp decline)
   - Imports up 30% while self-loop production fell 10%
   - Shift from balanced to import-dependent model

3. **DC's complete import dependency unchanged**
   - Zero agricultural production (urban distribution hub)
   - 53% import decline suggests population/demand shifts
   - Vulnerable to supply chain disruptions

4. **Regional trade patterns shifting dramatically**
   - VA export collapse (-35%) indicates market changes
   - MD import surge (+30%) compensates for production decline
   - Transportation corridors adapting to new flow patterns

**Policy Recommendations:**
- Investigate causes of VA export decline (market loss? climate? policy?)
- Support MD agricultural production to reverse self-reliance decline
- Strengthen regional supply chain resilience given dependencies
- Monitor DC's declining import volumes (population trends? food sourcing changes?)

**Visuals:**
- `new_visualizations/8_self_sufficiency_dashboard.png`
- `new_visualizations/10_dc_distribution_hub_analysis.png` (inset)and inter-regional distribution
   - Disruptions to VA agriculture would impact entire metro region
   - DC's urban nature requires robust supply chain resilience

**Visual:** `08_comprehensive_dashboard.png`

---

## Additional Notes:

### Excluded Visualizations (not used in PPT):
- `04_export_by_commodity.png` - Too detailed for overview presentation
- `05_import_by_commodity.png` - Too detailed for overview presentation
- `06_flow_matrix_heatmap.png` - Replaced by more detailed version (#15)
- `11_commodity_market_share.png` - Too granular for main narrative
- `17_commodity_flow_matrix.png` - Too data-heavy for slide format

### Presentation Flow:
1. **Setup (Slides 1-2):** Context and objectives
2. **Trade Analysis (Slides 3-4):** International flows and self-reliance
3. **Regional Dynamics (Slides 5-6):** Consumption and intraregional patterns
4. **Comparative Analysis (Slides 7-9):** Trade balance, commodities, and comprehensive metrics
5. **Synthesis (Slide 10):** Conclusions and strategic insights

### Design Recommendations:
- Use consistent color scheme: DC (Red), MD (Orange), VA (Green)
- Keep text minimal, let visualizations tell the story
- Add data callouts on charts for emphasis
- Include FAF logo and GWU branding if applicable
- Estimated presentation time: 15-20 minutes
