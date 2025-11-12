import pandas as pd
from sqlalchemy import create_engine

USER = "root"
PASSWORD = "123456"
HOST = "localhost"
PORT = 3306
DB = "sales_analysis"

df = pd.read_csv("retail_sales.csv", parse_dates=['Date'])
engine = create_engine(f"mysql+pymysql://{USER}:{PASSWORD}@{HOST}:{PORT}/{DB}")
df.to_sql("sales_data", engine, if_exists="append", index=False, chunksize=500)
print("Data loaded into MySQL table sales_data")