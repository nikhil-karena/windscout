# WindScout - Interactive Wind Site Assessment Dashboard

A professional, interactive Python application demonstrating exploratory data analysis (EDA) for renewable energy engineering. Built specifically to replicate the foundational data profiling performed in Wind Site Assessment workflows.

## Project Overview

WindScout automatically fetches, cleans, and visualizes one year of hourly wind speed data from the NASA POWER API. It computes vital engineering statistics and provides an interactive interface for assessing the viability of wind resources at various locations.

**Focus Areas:** Clean code architecture, Pandas data manipulation, Streamlit dashboarding, and engineering-oriented communication.

## Features
- **Automated Data Pipeline:** Queries the NASA POWER API for 50-meter wind speed data (`WS50M`).
- **Data Preprocessing:** Handles missing values, datetime conversions, and feature engineering.
- **Interactive Visualization:** Utilizes Plotly for zoomable time series, distributions, and boxplots.
- **Engineering Statistics:** Calculates industry-standard metrics (Mean, P25, P75, % above threshold speeds).
- **Automated Insights:** Generates dynamic, factual observations based on the loaded dataset.

![WindScout Preview](figures/dashboard_snapshot.png)

## Technology Stack
- **Python 3.12+**
- `pandas` & `numpy` - Data Processing
- `requests` - API Integration
- `plotly` - Data Visualization
- `streamlit` - Dashboard Framework