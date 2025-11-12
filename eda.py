import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("outputs", exist_ok=True)
df = pd.read_csv("retail_sales.csv", parse_dates=["Date"])

with open("outputs/eda_summary.txt","w") as f:
    f.write("=== Dataset Overview ===\n")
    f.write(str(df.head(5))+"\n\n")
    f.write("=== Summary Statistics ===\n")
    f.write(str(df.describe(include='all'))+"\n\n")
    f.write("Total records: "+str(len(df))+"\n")
    f.write("Total sales overall: "+str(df['Total_Sales'].sum())+"\n")
    f.write("Total profit overall: "+str(df['Profit'].sum())+"\n")

df['Month'] = df['Date'].dt.to_period('M').astype(str)
monthly = df.groupby('Month')['Total_Sales'].sum().reset_index()
plt.figure(figsize=(10,5))
plt.plot(monthly['Month'], monthly['Total_Sales'], marker='o')
plt.xticks(rotation=45)
plt.title("Monthly Sales Trend")
plt.tight_layout()
plt.savefig("outputs/sales_trend_chart.png")
plt.close()

reg = df.groupby('Region')['Total_Sales'].sum().sort_values(ascending=False)
plt.figure(figsize=(8,5))
reg.plot(kind='bar')
plt.title("Sales by Region")
plt.tight_layout()
plt.savefig("outputs/regional_sales_chart.png")
plt.close()

cat = df.groupby('Category')['Total_Sales'].sum().sort_values(ascending=False)
plt.figure(figsize=(8,5))
cat.plot(kind='bar')
plt.title("Sales by Category")
plt.tight_layout()
plt.savefig("outputs/category_performance_chart.png")
plt.close()

print('EDA done')