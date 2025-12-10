
# analysis_and_forecast.py
import os
import pandas as pd
import matplotlib.pyplot as plt
from datetime import timedelta

DATA_CSV = r"/mnt/data/Daily_Public_Transport_Passenger_Journeys_by_Service_Type_20250603.csv"

os.makedirs("outputs", exist_ok=True)

def load_data(path=DATA_CSV):
    df = pd.read_csv(path)
    df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)
    df = df.sort_values('Date').reset_index(drop=True)
    return df

def summary_lines(df, n=4):
    head = df.head(n)
    rows, cols = df.shape
    mean_parts = []
    for c in df.columns:
        if c != 'Date':
            mean_val = round(df[c].mean(),1)
            mean_parts.append(c + ': mean=' + str(mean_val))
    lines = [
        'Source file: ' + DATA_CSV,
        'Rows: ' + str(rows) + ', Columns: ' + str(cols),
        'Columns mean: ' + ', '.join(mean_parts),
        'First 4 rows:\n' + head.to_csv(index=False)
    ]
    return '\n'.join(lines)

def plot_time_series(df):
    plt.figure(figsize=(10,4))
    plt.plot(df['Date'], df['Rapid Route'], label='Rapid Route')
    plt.plot(df['Date'], df['Local Route'], label='Local Route')
    plt.plot(df['Date'], df['Light Rail'], label='Light Rail')
    plt.legend()
    plt.title('Rapid vs Local vs Light Rail - Time Series')
    plt.xlabel('Date'); plt.ylabel('Passengers')
    plt.tight_layout(); plt.savefig('outputs/insight_rapid_local_lightrail.png'); plt.close()

def plot_scatter_corr(df):
    plt.figure(figsize=(6,5))
    plt.scatter(df['Local Route'], df['Rapid Route'], s=8)
    plt.title('Local Route vs Rapid Route (scatter)')
    plt.xlabel('Local Route'); plt.ylabel('Rapid Route')
    plt.tight_layout(); plt.savefig('outputs/insight_local_rapid_scatter.png'); plt.close()

def plot_school_seasonality(df):
    plt.figure(figsize=(10,4))
    plt.plot(df['Date'], df['School'])
    plt.title('School Transport Over Time')
    plt.xlabel('Date'); plt.ylabel('Passengers')
    plt.tight_layout(); plt.savefig('outputs/insight_school_seasonality.png'); plt.close()

def plot_light_rail_trend(df):
    plt.figure(figsize=(10,4))
    plt.plot(df['Date'], df['Light Rail'])
    plt.title('Light Rail Ridership Over Time')
    plt.xlabel('Date'); plt.ylabel('Passengers')
    plt.tight_layout(); plt.savefig('outputs/insight_lightrail_trend.png'); plt.close()

def plot_peak_weekday_box(df):
    df2 = df.copy()
    df2['Weekday'] = df2['Date'].dt.day_name()
    plt.figure(figsize=(8,4))
    df2.boxplot(column='Peak Service', by='Weekday', grid=False)
    plt.title('Peak Service by Weekday'); plt.suptitle('')
    plt.xlabel('Weekday'); plt.ylabel('Passengers')
    plt.tight_layout(); plt.savefig('outputs/insight_peak_weekday_box.png'); plt.close()

def seasonal_naive_forecast(df, target_cols, days=7):
    last_date = df['Date'].max()
    forecasts = []
    for i in range(1, days+1):
        fdate = last_date + timedelta(days=i)
        ref_date = fdate - timedelta(days=7)
        row = df[df['Date']==ref_date]
        if not row.empty:
            vals = {c: int(row.iloc[0][c]) for c in target_cols}
        else:
            vals = {c: int(df[c].iloc[-1]) for c in target_cols}
        vals['Date'] = fdate
        forecasts.append(vals)
    return pd.DataFrame(forecasts).set_index('Date')

def save_forecast_csv(forecast_df):
    forecast_df.to_csv('outputs/7day_forecast.csv')

def plot_forecast(df, forecast_df, col):
    plt.figure(figsize=(10,4))
    recent = df.set_index('Date')[[col]].last('60D')
    plt.plot(recent.index, recent[col], label='History')
    plt.plot(forecast_df.index, forecast_df[col], marker='o', linestyle='--', label='Forecast (Seasonal Naive)')
    plt.title('7-day Forecast for ' + col)
    plt.xlabel('Date'); plt.ylabel('Passengers'); plt.legend()
    plt.tight_layout(); plt.savefig('outputs/forecast_' + col.replace(' ','_') + '.png'); plt.close()

def main():
    df = load_data()
    print(summary_lines(df))
    plot_time_series(df); plot_scatter_corr(df); plot_school_seasonality(df)
    plot_light_rail_trend(df); plot_peak_weekday_box(df)
    targets = ['Local Route','Light Rail','Peak Service','Rapid Route','School']
    forecast_df = seasonal_naive_forecast(df, targets, days=7)
    save_forecast_csv(forecast_df)
    for c in targets:
        plot_forecast(df, forecast_df, c)
    print('Outputs saved in ./outputs (plots and 7day_forecast.csv)')

if __name__ == '__main__':
    main()
