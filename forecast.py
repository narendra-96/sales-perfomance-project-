import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("outputs", exist_ok=True)
df = pd.read_csv("retail_sales.csv", parse_dates=['Date'])
monthly = df.set_index('Date').resample('M')['Total_Sales'].sum().reset_index()
monthly['pct_change'] = monthly['Total_Sales'].pct_change()
avg_growth = monthly['pct_change'].dropna().tail(12).mean()
last_val = monthly['Total_Sales'].iloc[-1]
last_date = monthly['Date'].iloc[-1]

future = []
for i in range(1,4):
    val = last_val * (1 + (avg_growth if not pd.isna(avg_growth) else 0.05))**i
    future.append({'Date': last_date + pd.DateOffset(months=i), 'Forecasted_Sales': val})

fdf = pd.DataFrame(future)
fdf.to_csv('outputs/forecast_output.csv', index=False)

plt.figure(figsize=(10,5))
plt.plot(monthly['Date'], monthly['Total_Sales'], label='Actual', marker='o')
plt.plot(fdf['Date'], fdf['Forecasted_Sales'], label='Forecast', marker='x', linestyle='--')
plt.legend()
plt.title('Sales Forecast (3 months)')
plt.tight_layout()
plt.savefig('outputs/sales_forecast_chart.png')
plt.close()
print('Forecast done')