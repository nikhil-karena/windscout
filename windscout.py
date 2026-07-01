import streamlit as st
from pathlib import Path
import pandas as pd

from src.data_loader import download_nasa_power_data
from src.preprocessing import clean_and_preprocess
from src.statistics import compute_engineering_metrics
from src.visualizations import (
    plot_time_series,
    plot_monthly_average,
    plot_wind_distribution,
    plot_monthly_boxplots
)

st.set_page_config(page_title="WindScout | Site Assessment", layout="wide")
DATA_DIR = Path("data")
DEFAULT_YEAR = 2025

LOCATIONS = {
    "Bremen": {"lat": 53.0793, "lon": 8.8017},
    "Hamburg": {"lat": 53.5511, "lon": 9.9937},
    "North Sea (Offshore)": {"lat": 54.5000, "lon": 6.0000},
    "Copenhagen": {"lat": 55.6761, "lon": 12.5683},
    "Aberdeen": {"lat": 57.1497, "lon": -2.0943}
}

@st.cache_data(show_spinner="Fetching wind data...")
def load_data(lat: float, lon: float, year: int) -> pd.DataFrame:
    raw_df = download_nasa_power_data(lat, lon, year, DATA_DIR)
    clean_df = clean_and_preprocess(raw_df)
    return clean_df

st.sidebar.title("WindScout Controls")
selected_location = st.sidebar.selectbox("Select Location", list(LOCATIONS.keys()))
lat = LOCATIONS[selected_location]["lat"]
lon = LOCATIONS[selected_location]["lon"]

st.sidebar.markdown(f"**Coordinates:** \n- Lat: {lat}\n- Lon: {lon}")
st.sidebar.markdown(f"**Dataset:** NASA POWER (WS50M)\n**Year:** {DEFAULT_YEAR}")

if st.sidebar.button("Refresh Data Cache"):
    st.cache_data.clear()
    st.rerun()

try:
    df = load_data(lat, lon, DEFAULT_YEAR)
    metrics = compute_engineering_metrics(df)
except Exception as e:
    st.error(f"Error loading data: {e}")
    st.stop()

st.title("WindScout - Wind Site Assessment Dashboard")
st.markdown("Exploratory wind resource analysis using hourly 50m wind speed data.")
st.divider()

st.subheader("Key Performance Indicators (KPIs)")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Average Wind Speed", f"{metrics.get('mean_ws', 0):.2f} m/s")
col2.metric("Maximum Wind Speed", f"{metrics.get('max_ws', 0):.2f} m/s")
col3.metric("Hours > 5 m/s", f"{metrics.get('pct_above_5', 0):.1f} %")
col4.metric("Highest Wind Month", metrics.get('highest_month', 'N/A'))
st.divider()

st.subheader("Time Series Analysis")
st.plotly_chart(plot_time_series(df), use_container_width=True)

col_left, col_right = st.columns(2)
with col_left:
    st.subheader("Monthly Average Wind Speed")
    st.plotly_chart(plot_monthly_average(df), use_container_width=True)

with col_right:
    st.subheader("Wind Speed Distribution")
    st.plotly_chart(plot_wind_distribution(df), use_container_width=True)

st.subheader("Seasonal Variability")
st.plotly_chart(plot_monthly_boxplots(df), use_container_width=True)
st.divider()


st.subheader("Engineering Insights")
st.markdown(f"""
Based on the objective analysis of the {DEFAULT_YEAR} dataset for **{selected_location}**:
* **Baseline Resource:** The average wind speed at 50m is **{metrics.get('mean_ws', 0):.2f} m/s**, with a recorded maximum of **{metrics.get('max_ws', 0):.2f} m/s**.
* **Turbine Operational Potential:** Approximately **{metrics.get('pct_above_5', 0):.1f}%** of the hourly observations exceed 5 m/s, suggesting strong viability for standard cut-in wind speeds. 
* **High-Yield Conditions:** Speeds exceed 8 m/s during **{metrics.get('pct_above_8', 0):.1f}%** of the year.
* **Seasonal Profile:** The highest average wind speeds occur in **{metrics.get('highest_month', 'N/A')}**, while **{metrics.get('lowest_month', 'N/A')}** exhibits the lowest wind activity.
* **Data Quality:** The dataset contains {metrics.get('total_obs')} observations with a valid data rate of {metrics.get('valid_pct', 0):.1f}%.
""")