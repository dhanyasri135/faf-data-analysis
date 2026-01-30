import geopandas as gpd
import folium
from folium import GeoJson
import json

# ----------------------------
# 1) Inputs (from your message)
# ----------------------------

# FAF counties (FIPS)
faf_fips = {
    "11001",  # District of Columbia
    "24009",  # Calvert, MD
    "24017",  # Charles, MD
    "24021",  # Frederick, MD
    "24031",  # Montgomery, MD
    "24033",  # Prince George's, MD

    "51013",  # Arlington, VA
    "51043",  # Clarke, VA
    "51047",  # Culpeper, VA
    "51059",  # Fairfax County, VA
    "51061",  # Fauquier, VA
    "51107",  # Loudoun, VA
    "51153",  # Prince William, VA
    "51157",  # Rappahannock, VA
    "51177",  # Spotsylvania, VA
    "51179",  # Stafford, VA
    "51187",  # Warren, VA

    "51510",  # Alexandria City, VA
    "51600",  # Fairfax City, VA
    "51610",  # Falls Church City, VA
    "51630",  # Fredericksburg City, VA
    "51683",  # Manassas City, VA
    "51685",  # Manassas Park City, VA
}

# MWCOG counties (FIPS) — using exactly what you provided
mwcog_fips = {
    "11001",  # DC

    "24003",  # Anne Arundel, MD
    "24009",  # Calvert, MD
    "24013",  # Carroll, MD
    "24017",  # Charles, MD
    "24021",  # Frederick, MD
    "24027",  # Howard, MD
    "24031",  # Montgomery, MD
    "24033",  # Prince George's, MD
    "24037",  # St. Mary's, MD
    "24043",  # Washington, MD

    "51013",  # Arlington, VA
    "51043",  # Clarke, VA
    "51047",  # Culpeper, VA
    "51059",  # Fairfax County, VA
    "51061",  # Fauquier, VA
    "51099",  # King George, VA
    "51107",  # Loudoun, VA
    "51153",  # Prince William, VA
    "51157",  # Rappahannock, VA
    "51179",  # Stafford, VA

    "54037",  # Jefferson, WV
}

# -----------------------------------------
# 2) Load US Counties geometry (TIGER/Line)
# -----------------------------------------
# If this URL is blocked on your network, download the ZIP once and point to the local file path.
counties_url = "https://www2.census.gov/geo/tiger/TIGER2023/COUNTY/tl_2023_us_county.zip"
counties = gpd.read_file(counties_url)

# Build 5-digit county FIPS = STATEFP + COUNTYFP
counties["FIPS"] = counties["STATEFP"] + counties["COUNTYFP"]

# --------------------------------------
# 3) Membership + difference categories
# --------------------------------------
counties["is_faf"] = counties["FIPS"].isin(faf_fips).astype(int)
counties["is_mwcog"] = counties["FIPS"].isin(mwcog_fips).astype(int)

def classify(faf, mw):
    if faf == 1 and mw == 1:
        return "Both"
    if faf == 1 and mw == 0:
        return "FAF only"
    if faf == 0 and mw == 1:
        return "MWCOG only"
    return "Neither"

counties["CATEGORY"] = counties.apply(lambda r: classify(r["is_faf"], r["is_mwcog"]), axis=1)

# Focus on just your relevant counties (recommended)
focus = counties[counties["CATEGORY"] != "Neither"].copy()

# Kepler likes EPSG:4326 (lat/lon)
focus = focus.to_crs(epsg=4326)

# Keep useful fields
focus = focus[["FIPS", "NAME", "STATEFP", "CATEGORY", "geometry"]].copy()

# --------------------------------------
# 4) Create Folium map centered on DMV region
# --------------------------------------
# Define colors for each category
color_mapping = {
    "Both": "#2E86AB",         # Blue
    "FAF only": "#F6AE2D",     # Yellow/Gold
    "MWCOG only": "#C73E1D",   # Red
    "Neither": "#D3D3D3",      # Light Gray (not used due to filter)
    "All FAF": "#7B2CBF",      # Purple
    "All MWCOG": "#06A77D"     # Teal/Green
}

def style_function(feature):
    """Style each county based on its category"""
    category = feature['properties']['CATEGORY']
    return {
        'fillColor': color_mapping.get(category, '#D3D3D3'),
        'color': '#141414',  # Border color (dark)
        'weight': 0.7,
        'fillOpacity': 0.65,
        'opacity': 0.85
    }

def highlight_function(feature):
    """Highlight style when hovering"""
    return {
        'fillOpacity': 0.85,
        'weight': 2
    }

# Create the map centered on DMV region
m = folium.Map(
    location=[38.95, -77.1],
    zoom_start=8,
    tiles='CartoDB dark_matter'
)

# Create separate layers for each category
categories = {
    "Both": focus[focus["CATEGORY"] == "Both"].copy(),
    "FAF only": focus[focus["CATEGORY"] == "FAF only"].copy(),
    "MWCOG only": focus[focus["CATEGORY"] == "MWCOG only"].copy(),
    "All FAF": focus[focus["CATEGORY"].isin(["Both", "FAF only"])].copy(),
    "All MWCOG": focus[focus["CATEGORY"].isin(["Both", "MWCOG only"])].copy()
}

# Add a layer for each category
for category_name, category_data in categories.items():
    if not category_data.empty:
        # Create a style function specific to this category
        def make_style_function(cat_name, cat_data):
            def style_func(feature):
                fill_color = color_mapping[cat_name]
                
                return {
                    'fillColor': fill_color,
                    'color': '#141414',  # Border color (dark)
                    'weight': 0.7,
                    'fillOpacity': 0.65,
                    'opacity': 0.85
                }
            return style_func
        
        geo_json_layer = GeoJson(
            category_data.to_json(),
            name=category_name,
            style_function=make_style_function(category_name, category_data),
            highlight_function=highlight_function,
            tooltip=folium.GeoJsonTooltip(
                fields=['NAME', 'STATEFP', 'FIPS', 'CATEGORY'],
                aliases=['County:', 'State:', 'FIPS:', 'Category:'],
                localize=True,
                sticky=False,
                labels=True,
                style="""
                    background-color: #F0EFEF;
                    border: 2px solid black;
                    border-radius: 3px;
                    box-shadow: 3px;
                """,
                max_width=800,
            ),
            show=(category_name in ["Both", "FAF only", "MWCOG only"])  # Only show individual categories by default
        )
        geo_json_layer.add_to(m)

# Add a legend
legend_html = '''
<div style="position: fixed; 
     top: 10px; left: 10px; width: 180px; height: 190px; 
     background-color: white; border:2px solid grey; z-index:9999; 
     font-size:14px; padding: 10px">
     <p style="margin:0; font-weight:bold;">County Categories</p>
     <p style="margin:5px 0;"><span style="background-color:#2E86AB; 
        padding: 2px 10px; margin-right: 5px;"></span>Both</p>
     <p style="margin:5px 0;"><span style="background-color:#F6AE2D; 
        padding: 2px 10px; margin-right: 5px;"></span>FAF only</p>
     <p style="margin:5px 0;"><span style="background-color:#C73E1D; 
        padding: 2px 10px; margin-right: 5px;"></span>MWCOG only</p>
     <p style="margin:5px 0;"><span style="background-color:#7B2CBF; 
        padding: 2px 10px; margin-right: 5px;"></span>All FAF</p>
     <p style="margin:5px 0;"><span style="background-color:#06A77D; 
        padding: 2px 10px; margin-right: 5px;"></span>All MWCOG</p>
</div>
'''
m.get_root().html.add_child(folium.Element(legend_html))

# Add layer control
folium.LayerControl().add_to(m)

# --------------------------------------
# 5) Save the interactive map
# --------------------------------------
output_html = "faf_vs_mwcog_folium.html"
m.save(output_html)

print(f"✅ Saved interactive map to: {output_html}")
