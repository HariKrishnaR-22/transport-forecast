# seasonal_naive_model.py
from datetime import timedelta
import pandas as pd

def seasonal_naive(df, target_col, forecast_start_date=None, horizon=7, season_length_days=7):
    if forecast_start_date is None:
        forecast_start_date = df['Date'].max()
    forecasts = []
    for i in range(1, horizon+1):
        fdate = forecast_start_date + timedelta(days=i)
        ref = fdate - timedelta(days=season_length_days)
        row = df[df['Date']==ref]
        if not row.empty:
            val = row.iloc[0][target_col]
        else:
            val = df[target_col].iloc[-1]
        forecasts.append({'Date': fdate, 'Forecast': val})
    return pd.DataFrame(forecasts).set_index('Date')
