# Transport Passenger Journeys — Analysis & Seasonal Naive Forecast

Dataset source file: `Daily_Public_Transport_Passenger_Journeys_by_Service_Type_20250603.csv`  
The dataset “Daily Public Transport Passenger Journeys by Service Type” originates from the Singapore Land Transport Authority (LTA) DataMall, which is the official open-data platform maintained by the Singapore government. The dataset provides daily ridership statistics across different public transport service types, including Local Route, Rapid Route, Light Rail (LRT), Peak Service, School Service, and Other transport categories.
Rows: 1918 ; Columns: 7

What the dataset contains (4 sample rows):
```
Date,Local Route,Light Rail,Peak Service,Rapid Route,School,Other
2024-08-30,16436,10705,225,19026,3925,59.0
2023-09-15,15499,10671,267,18421,4519,61.0
2021-12-28,1756,2352,0,3775,0,13.0
2023-01-11,10536,8347,223,14072,0,48.0

```
_Columns explanation_:  
- Date — calendar date of observation (day-month-year format)  
- Local Route / Light Rail / Peak Service / Rapid Route / School / Other — daily passenger counts by service type.

---

Insights 
Each insight below shows how it was discovered and where to find the visualization in the `outputs/` folder.

1. Rapid Route is the highest-used service
   - How discovered:summary statistics (mean, max).  
   - Visual: `outputs/insight_rapid_local_lightrail.png`  

2. Strong correlation across major services 
   - How discovered:correlation matrix and scatter plot (Local vs Rapid).  
   - Visual: `outputs/insight_local_rapid_scatter.png`  

3. School transport shows seasonality 
   - How discovered: time-series showing blocks of zero values on holidays/weekends.  
   - Visual:`outputs/insight_school_seasonality.png`  

4. Light Rail ridership is increasing over time 
   - How discovered: time-series trend plot.  
   -Visual: `outputs/insight_lightrail_trend.png`  

5. Peak Service concentrated on weekdays
   - How discovered: weekday boxplot of Peak Service.  
   - Visual:`outputs/insight_peak_weekday_box.png`  

---

## Forecasting (Seasonal Naive)
### What is Seasonal Naive?
Seasonal Naive forecasting uses the value from the previous season as the forecast. For daily data with weekly seasonality, forecast for day D = observed value at D - 7 days.

### Why chosen?
- Simple, transparent baseline for seasonal data.  
- Works well when weekly patterns are strong (which the dataset shows for school & peak services).  
- Low complexity — easy to explain in the technical report.

### Pros 
Pros: interpretable, requires no training, robust when seasonality is stable.  

### implementation
the file `analysis_and_forecast.py` and `seasonal_naive_model.py` are to be intiaited. The script generates a 7-day forecast for: Local Route, Light Rail, Peak Service, Rapid Route, School and saves `outputs/7day_forecast.csv` and plots `outputs/forecast_<service>.png`.

---

