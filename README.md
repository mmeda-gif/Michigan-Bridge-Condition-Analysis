# Michigan Bridge Condition Change Analysis (2019--2025)
## Live Interactive Dashboard

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://michigan-bridge-condition-analysis.streamlit.app/)

Explore Michigan bridge condition changes, interactive maps, traffic patterns, and maintenance priorities through the live dashboard.


### Interactive GIS Dashboard \| Python \| Transportation Infrastructure Analysis

## Project Overview

This project analyzes changes in Michigan bridge conditions between 2019 and 2025 using Federal Highway Administration (FHWA) National Bridge Inventory data.

The goal is to identify bridges that experienced condition deterioration or improvement, explore geographic patterns, and examine how bridge age and traffic volume relate to infrastructure conditions.

An interactive dashboard developed using Python and Streamlit allows users to explore bridge records, visualize changes on a map, apply filters, and download analysis results.

## Research Objectives

-   Compare Michigan bridge condition ratings between 2019 and 2025.
-   Identify bridges with declining, improving, or unchanged condition ratings.
-   Visualize the geographic distribution of bridge condition changes.
-   Examine bridge age and average daily traffic.
-   Identify high-traffic bridges with declining conditions.
-   Develop an interactive GIS dashboard to support exploratory infrastructure asset management.

## Data Sources

**Federal Highway Administration (FHWA) --- National Bridge Inventory (NBI)**

-   2019 bridge inventory
-   2025 bridge inventory
-   Study area: Michigan, United States

The analysis uses bridge identifiers, condition ratings, construction years, traffic volumes, and geographic coordinates.

## Technologies Used

-   **Python:** Data processing and automation
-   **Pandas:** Data cleaning, comparison, and statistical summaries
-   **GeoPandas:** Geospatial data processing
-   **Folium:** Interactive bridge mapping
-   **Streamlit:** Interactive dashboard development
-   **Altair:** Interactive statistical charts
-   **Streamlit-Folium:** Integration of Folium maps into Streamlit
-   **Jupyter Notebook:** Data analysis and documentation
-   **GeoPackage:** Storage of processed geospatial bridge records

## Methodology

1.  Imported the 2019 and 2025 FHWA bridge inventory datasets.
2.  Cleaned and standardized bridge records.
3.  Matched bridge records across the two inventory years.
4.  Compared condition ratings to identify improvement, deterioration, or no change.
5.  Classified bridges into Good, Fair, and Poor condition categories.
6.  Analyzed bridge age and average daily traffic.
7.  Created exploratory maintenance priority categories.
8.  Exported processed geospatial records to a GeoPackage.
9.  Developed an interactive Streamlit dashboard with charts, maps, filters, and downloadable CSV files.

## Key Findings

A total of **11,143 Michigan bridges** were included in the matched-record analysis.

  Condition Change     Number of Bridges   Percentage
  ------------------ ------------------- ------------
  Declined                         3,606       32.36%
  Improved                         1,061        9.52%
  Unchanged                        6,476       58.12%
  **Total**                   **11,143**     **100%**

The results show that most matched bridges maintained unchanged condition ratings between 2019 and 2025. Approximately one-third experienced declines, while a smaller proportion improved.

These results describe changes in inventory condition ratings and should not be interpreted as direct measures of bridge safety.

## Interactive Dashboard Features

The dashboard is organized into five tabs:

**1. Overview**

Displays total bridges analyzed, condition change statistics, and charts showing numerical rating changes and 2025 condition categories.

**2. Interactive Map**

Shows the geographic distribution of Michigan bridges with color-coded markers:

-   Red: Declined
-   Green: Improved
-   Blue: Unchanged

Users can filter bridge records by condition change and exploratory maintenance priority.

**3. Condition Analysis**

Compares Good, Fair, and Poor condition categories in 2019 and 2025 using grouped bar charts and a color-coded transition matrix. A table lists the 20 bridges with the largest numerical rating declines. Remaining in the same condition category does not necessarily mean the numerical rating was unchanged.

**4. Traffic & Priority**

Includes interactive traffic-volume filters, a table and map of declining bridges with average daily traffic above 5,000 vehicles in the 2019 inventory, bridge age distribution in 2025, and average daily traffic grouped by 2025 condition category.

**5. Downloads**

Allows users to export bridge condition summaries, filtered bridge records, and high-traffic declining bridge records as CSV files.

## Project Structure

Key files and folders:

``` text
Michigan_Bridge_Analysis/
├── app.py
├── Bridge_Condition_Analysis.ipynb
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/
├── Data/
└── outputs/
    ├── Michigan_Bridge_Priority_Analysis.csv
    └── Michigan_Bridge_Conditions_2025.gpkg
```

The notebook documents the analysis workflow, while `app.py` uses the processed outputs to render the dashboard. Additional analysis maps and charts are stored in `outputs/`.

## Running the Dashboard

Clone or download this repository and open a terminal in the project folder. Install the required packages in your Python environment and run the Streamlit application.

Install dependencies:

``` bash
python -m pip install -r requirements.txt
```

Launch the dashboard:

``` bash
python -m streamlit run app.py
```

Open <http://localhost:8501> in your browser. The processed CSV and GeoPackage listed above must be available in the `outputs` folder for the complete dashboard to work. The notebook is not required to launch the dashboard when these processed files are present.

## Applications

This project demonstrates how Python and GIS can support:

-   Transportation infrastructure monitoring
-   Bridge condition change analysis
-   Exploratory infrastructure asset screening
-   Geospatial data visualization
-   GIS workflow automation
-   Data-driven transportation planning

## Limitations

Bridge condition ratings are based on available FHWA inventory records. Maintenance priority categories and traffic thresholds used in this project are exploratory and do not represent official engineering risk or safety assessments.

The analysis focuses on matched bridge records with available data for the comparison period. Traffic values come from the 2019 inventory and do not necessarily represent current traffic volumes. Bridge ages are estimated using the year-built information in the 2019 inventory. Descriptive comparisons do not establish that age or traffic caused condition deterioration.

## Project Status

Data analysis and interactive dashboard development are complete. The dashboard has been tested locally; GitHub publication and online deployment are pending.

## Author

Miriam Meda\
M.S. Geographic Information Science\
Michigan Technological University
