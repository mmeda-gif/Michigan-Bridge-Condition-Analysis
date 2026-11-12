
import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="Michigan Bridge Dashboard",
    page_icon="🌉",
    layout="wide"
)

st.title("Michigan Bridge Condition Dashboard")
st.markdown("""
This interactive GIS dashboard examines changes in Michigan bridge
conditions between 2019 and 2025 using Federal Highway Administration
(FHWA) National Bridge Inventory data.

The dashboard allows users to explore:

- Bridge condition improvements and declines
- Geographic patterns of bridge deterioration
- Maintenance priority categories
- Bridge age and traffic volume
- High-traffic bridges experiencing condition declines
- Downloadable bridge records and summary statistics

**Purpose:** To demonstrate how Python, GIS, and interactive
visualization can support transportation infrastructure monitoring
and exploratory asset management.
""")

# Load the analysis results
data_path = Path(__file__).parent / "outputs" / "Michigan_Bridge_Priority_Analysis.csv"

if not data_path.exists():
    st.error("Bridge analysis CSV file not found.")
    st.stop()

df = pd.read_csv(data_path, dtype={"Bridge_ID": str})

# Summary statistics
total_bridges = len(df)

declined = (df["Change_Category"] == "Declined").sum()
improved = (df["Change_Category"] == "Improved").sum()
unchanged = (df["Change_Category"] == "Unchanged").sum()

# Dashboard navigation tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Overview",
    "Interactive Map",
    "Condition Analysis",
    "Traffic & Priority",
    "Downloads"
])

with tab1:
    st.subheader("Bridge Condition Overview")
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Bridges Analyzed", f"{total_bridges:,}")
    col2.metric("Declined", f"{declined:,}")
    col3.metric("Improved", f"{improved:,}")
    col4.metric("Unchanged", f"{unchanged:,}")

    st.divider()

    st.subheader("Bridge Condition Changes")

    change_counts = df["Change_Category"].value_counts()

    st.bar_chart(change_counts)
    # Bridge condition summary for 2025
    st.divider()

    st.subheader("Michigan Bridge Conditions in 2025")

    condition_counts = (
        df["Condition_Category_2025"]
        .value_counts()
        .reindex(["Good", "Fair", "Poor"], fill_value=0)
    )

    st.bar_chart(condition_counts)

    st.caption(
        "Bridge condition categories are based on the "
        "FHWA National Bridge Inventory data for 2025."
    )

with tab2:
    st.subheader("Explore Bridge Records")
    st.subheader("Maintenance Priority Filter")

    priority_options = [
        "High",
        "Medium",
        "Low"
    ]

    selected_priorities = st.multiselect(
        "Select maintenance priority:",
        options=priority_options,
        default=priority_options
    )
    selected_changes = st.multiselect(
        "Select bridge condition changes:",
        options=["Declined", "Improved", "Unchanged"],
        default=["Declined", "Improved", "Unchanged"],
        key="shared_condition_filter"
    )
    priority_filtered = df[
        df["Maintenance_Priority"].isin(selected_priorities)
        & df["Change_Category"].isin(selected_changes)
    ].copy()

    st.write(
        "Bridges matching priority selection:",
        len(priority_filtered)
    )

    st.dataframe(
        priority_filtered,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Source: FHWA National Bridge Inventory (2019 and 2025). "
        "Maintenance priorities are exploratory, not official safety assessments."
    )


    # Interactive bridge map
    st.divider()
    st.subheader("Interactive Michigan Bridge Map")

    st.write(
        "Explore Michigan bridges and filter locations "
        "by condition change between 2019 and 2025."
    )

    import geopandas as gpd
    import folium
    from streamlit_folium import st_folium

    map_file = Path(__file__).parent / "outputs" / "Michigan_Bridge_Conditions_2025.gpkg"

    if map_file.exists():

        bridges_map = gpd.read_file(map_file)

        # Use geographic coordinates for Folium
        bridges_map = bridges_map.to_crs(epsg=4326)

        if "Change_Category" not in bridges_map.columns:
            st.error(
                "Change_Category is missing from the GeoPackage. "
                "Please export the updated bridge_clean layer."
            )
        else:
        

    # Filter map using the same bridges shown in the table
            filtered_map = bridges_map[
                bridges_map["Bridge_ID"].astype(str).isin(
                   priority_filtered["Bridge_ID"].astype(str)
              )
            ].copy() 

            st.write("Bridges matching selection:", len(filtered_map))

            m = folium.Map(
                location=[44.5, -85.5],
                zoom_start=6,
                tiles="OpenStreetMap"
            )

            colors = {
                "Declined": "red",
                "Improved": "green",
                "Unchanged": "blue"
            }

            for _, bridge in filtered_map.iterrows():

                if bridge.geometry is None or bridge.geometry.is_empty:
                    continue

                if bridge.geometry.geom_type != "Point":
                    continue

                category = bridge["Change_Category"]
            
                # Assign colors based on bridge condition change
                change_colors = {
                    "Declined": "red",
                    "Improved": "green",
                    "Unchanged": "blue"
                }

                marker_color = change_colors.get(category, "gray")

                folium.CircleMarker(
                    location=[
                        bridge.geometry.y,
                        bridge.geometry.x
                    ],
                    radius=4,
                    color=marker_color,
                    fill=True,
                    fill_color=marker_color,
                    fill_opacity=0.85,
                    weight=1,
                    tooltip=f"Bridge ID: {bridge['Bridge_ID']} | Change: {category}"
                ).add_to(m)

            legend_html = """
            <div style="
                position: fixed;
                bottom: 35px;
                left: 35px;
                z-index: 9999;
                background-color: white;
                padding: 12px;
                border: 2px solid gray;
                border-radius: 6px;
                font-size: 14px;
                color: black;
            ">
            <b>Bridge Condition Change</b><br>
            <span style="color:red;">●</span> Declined<br>
            <span style="color:green;">●</span> Improved<br>
            <span style="color:blue;">●</span> Unchanged
            </div>
            """

            m.get_root().html.add_child(folium.Element(legend_html))

            st_folium(m, width=1100, height=550, returned_objects=[])
    else:
        st.warning("Bridge GeoPackage not found in outputs folder.")
with tab3:
    # Compare bridge condition categories in 2019 and 2025
    st.divider()

    st.subheader("Bridge Conditions: 2019 vs. 2025")

    # Use the same bridge records for both years
    comparison = df[
        ["Condition_2019", "Condition_2025"]
    ].copy()

    # Convert condition ratings to numeric
    for col in ["Condition_2019", "Condition_2025"]:
        comparison[col] = pd.to_numeric(
            comparison[col], errors="coerce"
        )

    # Classify bridge condition using FHWA thresholds
    def classify_condition(rating):
        if pd.isna(rating):
            return None
        if 7 <= rating <= 9:
            return "Good"
        elif 5 <= rating <= 6:
            return "Fair"
        elif 0 <= rating <= 4:
            return "Poor"
        return None

    comparison["2019"] = comparison["Condition_2019"].apply(classify_condition)
    comparison["2025"] = comparison["Condition_2025"].apply(classify_condition)

    # Include only bridges with valid ratings in both years
    comparison = comparison.dropna(subset=["2019", "2025"])

    condition_comparison = pd.DataFrame({
        "2019": comparison["2019"].value_counts(),
        "2025": comparison["2025"].value_counts()
    }).reindex(["Good", "Fair", "Poor"], fill_value=0)

    st.bar_chart(condition_comparison)

    st.caption(
        "Comparison uses bridges with valid condition ratings "
        "in both 2019 and 2025."
    )
    # Bridge condition transition analysis
    st.divider()

    st.subheader("Bridge Condition Transitions: 2019–2025")

    # Compare condition categories for the same bridges
    transition_table = pd.crosstab(
        comparison["2019"],
        comparison["2025"]
    )

    # Arrange categories in a consistent order
    condition_order = ["Good", "Fair", "Poor"]

    transition_table = transition_table.reindex(
        index=condition_order,
        columns=condition_order,
        fill_value=0
    )

    # Display transition matrix
    st.dataframe(
        transition_table,
        use_container_width=True
    )

    st.caption(
        "Rows represent bridge condition in 2019, "
        "while columns represent bridge condition in 2025. "
        "Only bridges with valid ratings in both years are included."
    )
    # Identify bridges with the greatest condition decline
    st.divider()

    st.subheader("Bridges with the Greatest Condition Decline")

    # Create a copy of the bridge records
    declining_bridges = df.copy()

    # Convert condition changes to numeric
    declining_bridges["Condition_Change"] = pd.to_numeric(
        declining_bridges["Condition_Change"],
        errors="coerce"
    )

    # Keep bridges that experienced a decline
    declining_bridges = declining_bridges[
        declining_bridges["Condition_Change"] < 0
    ].copy()

    # Sort by largest decline first
    declining_bridges = declining_bridges.sort_values(
        "Condition_Change",
        ascending=True
    )

    # Select useful fields for the report
    decline_columns = [
        "Bridge_ID",
        "Condition_2019",
        "Condition_2025",
        "Condition_Change",
        "Year_Built_2019",
        "ADT_2019"
    ]

    st.dataframe(
        declining_bridges[decline_columns].head(20),
        hide_index=True,
        use_container_width=True
    )

    st.caption(
        "The table shows the 20 bridges with the largest "
        "decreases in condition ratings between 2019 and 2025. "
        "Results are intended for exploratory analysis."
    )

with tab4:
    # Traffic volume filter
    st.divider()

    st.subheader("Explore Bridges by Traffic Volume")

    # Prepare traffic data
    traffic_filter_df = df.copy()

    traffic_filter_df["ADT_2019"] = pd.to_numeric(
        traffic_filter_df["ADT_2019"],
        errors="coerce"
    )

    # Remove missing or invalid traffic values
    traffic_filter_df = traffic_filter_df[
        traffic_filter_df["ADT_2019"].notna()
        & (traffic_filter_df["ADT_2019"] >= 0)
    ].copy()

    # Define traffic categories
    traffic_filter_df["Traffic_Category"] = pd.cut(
        traffic_filter_df["ADT_2019"],
        bins=[-1, 1000, 5000, 20000, float("inf")],
        labels=[
            "Low (0–1,000)",
            "Moderate (1,001–5,000)",
            "High (5,001–20,000)",
            "Very High (Over 20,000)"
        ]
    )

    # Interactive traffic category filter
    selected_traffic = st.multiselect(
        "Select average daily traffic category:",
        options=list(traffic_filter_df["Traffic_Category"].cat.categories),
        default=list(traffic_filter_df["Traffic_Category"].cat.categories)
    )

    # Filter bridge records
    filtered_traffic = traffic_filter_df[
        traffic_filter_df["Traffic_Category"].isin(selected_traffic)
    ]

    st.write(
        "Bridges matching traffic selection:",
        len(filtered_traffic)
    )

    # Display selected bridge records
    st.dataframe(
        filtered_traffic[
            [
                "Bridge_ID",
                "ADT_2019",
                "Traffic_Category",
                "Condition_2019",
                "Condition_2025",
                "Condition_Change",
                "Change_Category"
            ]
        ],
        hide_index=True,
        use_container_width=True
    )
    # High-traffic bridges with declining conditions
    st.divider()

    st.subheader("High-Traffic Bridges with Declining Conditions")

    # Create a copy of the dataset
    risk_df = df.copy()

    # Convert required fields to numeric
    risk_df["ADT_2019"] = pd.to_numeric(
        risk_df["ADT_2019"], errors="coerce"
    )

    risk_df["Condition_Change"] = pd.to_numeric(
        risk_df["Condition_Change"], errors="coerce"
    )

    # Select bridges with high traffic and declining conditions
    high_traffic_declining = risk_df[
        (risk_df["ADT_2019"] > 5000) &
        (risk_df["Condition_Change"] < 0)
    ].copy()

    # Sort by largest condition decline, then highest traffic
    high_traffic_declining = high_traffic_declining.sort_values(
        by=["Condition_Change", "ADT_2019"],
        ascending=[True, False]
    )

    # Display number of bridges identified
    st.metric(
        "High-Traffic Bridges with Declining Conditions",
        len(high_traffic_declining)
    )

    # Display bridge records
    st.dataframe(
        high_traffic_declining[
            [
                "Bridge_ID",
                "ADT_2019",
                "Condition_2019",
                "Condition_2025",
                "Condition_Change",
                "Condition_Category_2025"
            ]
        ],
        hide_index=True,
        use_container_width=True
    )

    st.caption(
        "This exploratory screening identifies bridges with "
        "2019 average daily traffic above 5,000 vehicles and "
        "declining condition ratings between 2019 and 2025. "
        "It is not an official engineering risk assessment."
    )
    # Interactive map of high-traffic bridges with declining conditions
    st.divider()

    st.subheader("High-Traffic Bridge Deterioration Map")

    st.write(
        "This map highlights bridges with declining condition ratings "
        "between 2019 and 2025 and 2019 average daily traffic "
        "above 5,000 vehicles."
    )

    # Use the high-traffic declining bridges identified above
    high_traffic_ids = set(
        high_traffic_declining["Bridge_ID"].astype(str)
    )

    # Load the existing Michigan bridge GeoPackage
    map_path = (
        Path(__file__).parent
        / "outputs"
        / "Michigan_Bridge_Conditions_2025.gpkg"
    )

    if map_path.exists():
        import geopandas as gpd
        import folium
        from streamlit_folium import st_folium

        traffic_map_data = gpd.read_file(map_path)

        # Convert coordinates to latitude and longitude
        traffic_map_data = traffic_map_data.to_crs(epsg=4326)

        # Match bridge locations to high-traffic declining records
        traffic_map_data = traffic_map_data[
            traffic_map_data["Bridge_ID"].astype(str).isin(
                high_traffic_ids
            )
        ].copy()

        st.write(
            "Bridges displayed on map:",
            len(traffic_map_data)
        )

        traffic_map = folium.Map(
            location=[44.5, -85.5],
            zoom_start=6,
            tiles="OpenStreetMap"
        )

        for _, bridge in traffic_map_data.iterrows():

            if bridge.geometry is None or bridge.geometry.is_empty:
                continue

            if bridge.geometry.geom_type != "Point":
                continue

            folium.CircleMarker(
                location=[
                    bridge.geometry.y,
                    bridge.geometry.x
                ],
                radius=4,
                color="red",
                fill=True,
                fill_color="red",
                fill_opacity=0.85,
                weight=1,
                tooltip=f"Bridge ID: {bridge['Bridge_ID']}"
            ).add_to(traffic_map)

        st_folium(
            traffic_map,
            width=1100,
            height=550,
            returned_objects=[]
        )

    else:
        st.warning("Bridge GeoPackage not found.")

    # Bridge age analysis
    st.divider()

    st.subheader("Bridge Age Distribution in 2025")

    # Calculate bridge age
    df["Bridge_Age"] = 2025 - pd.to_numeric(
        df["Year_Built_2019"], errors="coerce"
    )

    # Remove missing or invalid ages
    valid_ages = df[
        df["Bridge_Age"].between(0, 200)
    ].copy()

    # Group bridges by age
    age_bins = [-1, 20, 40, 60, 80, 100, 200]
    age_labels = [
        "0–20 years",
        "21–40 years",
        "41–60 years",
        "61–80 years",
        "81–100 years",
        "Over 100 years"
    ]

    valid_ages["Age_Group"] = pd.cut(
        valid_ages["Bridge_Age"],
        bins=age_bins,
        labels=age_labels,
        include_lowest=True
    )

    age_counts = valid_ages["Age_Group"].value_counts().sort_index()

    st.bar_chart(age_counts)

    st.caption(
        "Bridge ages are estimated for 2025 using the "
        "year-built information from the 2019 bridge inventory."
    )
    # Traffic volume analysis
    st.divider()

    st.subheader("Average Daily Traffic by Bridge Condition")

    # Convert traffic data to numeric
    traffic_data = df.copy()

    traffic_data["ADT_2019"] = pd.to_numeric(
        traffic_data["ADT_2019"],
        errors="coerce"
    )

    # Remove missing or invalid traffic values
    traffic_data = traffic_data[
        traffic_data["ADT_2019"].notna()
        & (traffic_data["ADT_2019"] >= 0)
    ]

    # Calculate average daily traffic by bridge condition
    avg_traffic = (
        traffic_data.groupby("Condition_Category_2025")["ADT_2019"]
        .mean()
        .reindex(["Good", "Fair", "Poor"])
    )

    st.bar_chart(avg_traffic)

    st.caption(
        "Average daily traffic is based on 2019 inventory data, "
        "grouped by bridge condition in 2025."
    )

with tab5:
    # Download bridge condition summary
    st.divider()

    st.subheader("Download Bridge Condition Summary")

    summary_report = (
        df["Change_Category"]
        .value_counts()
        .reindex(["Declined", "Improved", "Unchanged"], fill_value=0)
        .rename_axis("Condition_Change")
        .reset_index(name="Number_of_Bridges")
    )

    summary_report["Percentage"] = (
        summary_report["Number_of_Bridges"] / len(df) * 100
    ).round(2)

    st.dataframe(summary_report, hide_index=True)

    st.download_button(
        label="Download Bridge Condition Summary (CSV)",
        data=summary_report.to_csv(index=False).encode("utf-8"),
        file_name="Michigan_Bridge_Condition_Summary_2019_2025.csv",
        mime="text/csv"
    )

     # Download high-traffic bridges with declining conditions
    st.divider()

    st.subheader("Download High-Traffic Bridge Records")

    st.write(
        "Download the records of bridges with 2019 average daily "
        "traffic above 5,000 vehicles and declining condition "
        "ratings between 2019 and 2025."
    )

    # Select useful fields for the CSV export
    export_columns = [
        "Bridge_ID",
        "ADT_2019",
        "Condition_2019",
        "Condition_2025",
        "Condition_Change",
        "Change_Category",
        "Maintenance_Priority"
    ]

    export_df = high_traffic_declining[export_columns].copy()

    # Convert the table to CSV
    export_csv = export_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download High-Traffic Declining Bridges (CSV)",
        data=export_csv,
        file_name="Michigan_High_Traffic_Declining_Bridges.csv",
        mime="text/csv"
    )

    st.caption(
        "These records are provided for exploratory infrastructure "
        "screening and do not represent an official safety assessment."
    )   

    # Download filtered bridge records
    csv_data = priority_filtered.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Filtered Bridge Records (CSV)",
        data=csv_data,
        file_name="Michigan_Filtered_Bridge_Records.csv",
        mime="text/csv"
    )

