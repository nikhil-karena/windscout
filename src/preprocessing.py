import pandas as pd
import numpy as np

def clean_and_preprocess(df: pd.DataFrame) -> pd.DataFrame:

    df = df.copy()

    df['datetime'] = pd.to_datetime(df['timestamp'], format='%Y%m%d%H')
    df = df.sort_values('datetime').reset_index(drop=True)

    df['WS50M'] = df['WS50M'].replace(-999.0, np.nan)

    df = df.drop_duplicates(subset=['datetime'])

    df['Year'] = df['datetime'].dt.year
    df['Month'] = df['datetime'].dt.month
    df['Day'] = df['datetime'].dt.day
    df['Hour'] = df['datetime'].dt.hour
    df['Month_Name'] = df['datetime'].dt.month_name()
    df['Season'] = df['Month'].map({
        12: 'Winter', 1: 'Winter', 2: 'Winter',
        3: 'Spring', 4: 'Spring', 5: 'Spring',
        6: 'Summer', 7: 'Summer', 8: 'Summer',
        9: 'Autumn', 10: 'Autumn', 11: 'Autumn'
    })

    return df