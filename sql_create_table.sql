CREATE DATABASE IF NOT EXISTS sales_analysis;
USE sales_analysis;
CREATE TABLE IF NOT EXISTS sales_data (
  OrderID VARCHAR(30) PRIMARY KEY,
  Date DATE,
  Region VARCHAR(50),
  Category VARCHAR(50),
  Product VARCHAR(100),
  Quantity INT,
  Unit_Price DECIMAL(12,2),
  Discount DECIMAL(5,2),
  Total_Sales DECIMAL(12,2),
  Profit DECIMAL(12,2)
);