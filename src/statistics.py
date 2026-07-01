import pandas as pd
from typing import Dict, Any

def compute_engineering_metrics(df: pd.DataFrame) -> Dict[str, Any]:

    wind_series = df['WS50M'].dropna()
    total_obs = len(df)
    valid_obs = len(wind_series)
    
    if valid_obs == 0:
        return {}

    metrics = {
        "mean_ws": wind_series.mean(),
        "median_ws": wind_series.median(),
        "max_ws": wind_series.max(),
        "min_ws": wind_series.min(),
        "std_ws": wind_series.std(),
        "p25_ws": wind_series.quantile(0.25),
        "p75_ws": wind_series.quantile(0.75),
        "total_obs": total_obs,
        "missing_obs": total_obs - valid_obs,
        "valid_pct": (valid_obs / total_obs) * 100,
        "pct_above_4": (wind_series > 4).mean() * 100,
        "pct_above_5": (wind_series > 5).mean() * 100,
        "pct_above_8": (wind_series > 8).mean() * 100,
    }

    monthly_avg = df.groupby('Month_Name')['WS50M'].mean()
    metrics["highest_month"] = monthly_avg.idxmax()
    metrics["lowest_month"] = monthly_avg.idxmin()

    return metrics