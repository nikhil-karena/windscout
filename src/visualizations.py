import plotly.express as px
import pandas as pd
import plotly.graph_objects as go

def plot_time_series(df: pd.DataFrame) -> go.Figure:

    fig = px.line(
        df, x='datetime', y='WS50M',
        title='Hourly Wind Speed (50m)',
        labels={'datetime': 'Date', 'WS50M': 'Wind Speed (m/s)'}
    )
    fig.update_layout(template="plotly_white", margin=dict(l=20, r=20, t=40, b=20))
    return fig

def plot_monthly_average(df: pd.DataFrame) -> go.Figure:

    monthly_avg = df.groupby(['Month', 'Month_Name'])['WS50M'].mean().reset_index()
    monthly_avg = monthly_avg.sort_values('Month')
    
    fig = px.bar(
        monthly_avg, x='Month_Name', y='WS50M',
        title='Average Wind Speed by Month',
        labels={'Month_Name': 'Month', 'WS50M': 'Average Wind Speed (m/s)'},
        color='WS50M', color_continuous_scale='Blues'
    )
    fig.update_layout(template="plotly_white", showlegend=False)
    return fig

def plot_wind_distribution(df: pd.DataFrame) -> go.Figure:

    fig = px.histogram(
        df, x='WS50M', nbins=50,
        title='Wind Speed Distribution',
        labels={'WS50M': 'Wind Speed (m/s)'},
        marginal='box', opacity=0.75
    )
    fig.update_layout(template="plotly_white", bargap=0.1)
    return fig

def plot_monthly_boxplots(df: pd.DataFrame) -> go.Figure:

    month_order = ['January', 'February', 'March', 'April', 'May', 'June',                               # Ensuring chronological order
                   'July', 'August', 'September', 'October', 'November', 'December']
    
    fig = px.box(
        df, x='Month_Name', y='WS50M',
        title='Wind Speed Variability by Month',
        labels={'Month_Name': 'Month', 'WS50M': 'Wind Speed (m/s)'},
        category_orders={"Month_Name": month_order}
    )
    fig.update_layout(template="plotly_white")
    return fig