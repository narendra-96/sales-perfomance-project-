from sqlalchemy import create_engine
try:
    engine = create_engine("mysql+pymysql://root:123456@localhost/sales_analysis")
    conn = engine.connect()
    print("✅ Connected successfully to MySQL database 'sales_analysis'")
    conn.close()
except Exception as e:
    print("❌ Connection failed:", e)