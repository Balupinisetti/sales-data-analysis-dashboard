# Sales Data Analysis Dashboard

## Project Overview

This project analyzes retail sales data from the Superstore dataset using Excel, MySQL, Python, and Power BI. The objective is to identify sales trends, regional performance, category performance, and top-selling products through data analysis and visualization.

## Project Objectives

- Analyze overall sales performance.
- Identify top-performing regions.
- Analyze sales by product category.
- Find top-selling products.
- Create interactive dashboards for business insights.

---

## Dataset

Dataset Used: Sample - Superstore

Total Records: 9,694

Key Columns:
- Order ID
- Order Date
- Customer Name
- Region
- Category
- Product Name
- Sales
- Quantity
- Discount
- Profit

---

## Tools & Technologies Used

- Microsoft Excel
- MySQL
- Python
- Pandas
- Matplotlib
- Power BI
- GitHub

---

## Project Workflow

### 1. Excel Analysis

Performed initial data exploration using Excel.

Tasks:
- Created Pivot Tables
- Analyzed Sales by Region
- Analyzed Profit by Category
- Created Excel Charts

---

### 2. MySQL Analysis

Created a database and imported the Superstore dataset.

Database:
```sql
CREATE DATABASE sales_analysis;
USE sales_analysis;
```

Sample Queries:

```sql
SELECT COUNT(*) AS total_rows
FROM sales;

SELECT ROUND(SUM(Sales),2) AS total_sales
FROM sales;

SELECT Region,
ROUND(SUM(Sales),2) AS total_sales
FROM sales
GROUP BY Region;

SELECT Category,
ROUND(SUM(Profit),2) AS total_profit
FROM sales
GROUP BY Category;

SELECT Product_Name,
ROUND(SUM(Sales),2) AS total_sales
FROM sales
GROUP BY Product_Name
ORDER BY total_sales DESC
LIMIT 10;
```

---

### 3. Python Analysis

Libraries Used:

```python
import pandas as pd
import matplotlib.pyplot as plt
```

Tasks:
- Loaded dataset using Pandas
- Checked dataset shape
- Checked column names
- Checked missing values
- Calculated total sales
- Analyzed sales by region
- Identified top-selling products

---

### 4. Data Visualization using Matplotlib

Created the following charts:

- Sales by Region
- Sales by Category
- Top 10 Products by Sales

---

### 5. Power BI Dashboard

Created an interactive dashboard containing:

- Total Sales KPI
- Total Profit KPI
- Total Quantity KPI
- Sales by Region
- Sales by Category
- Top 10 Products by Sales
- Region Filter (Slicer)

---

## Key Insights

### Sales by Region

West region generated the highest sales.

### Category Performance

Technology category recorded the highest sales.

### Top Products

Top-performing products contributed significantly to overall sales.

### Business Insight

Regional and category-level analysis helps identify growth opportunities and improve decision-making.

---

## Dashboard Preview

![Dashboard](Reports/dashboard_screenshot.png)

---

## Project Structure

```text
Sales Data Analysis Dashboard
│
├── Dataset
│   └── Sample - Superstore.csv
│
├── Excel
│   └── Sales_Analysis.xlsx
│
├── SQL
│   └── queries.sql
│
├── Python
│   ├── sales_analysis.py
│   └── charts
│
├── PowerBI
│   └── sales_dashboard.pbix
│
├── Reports
│   └── dashboard_screenshot.png
│
└── README.md
```

---

## Skills Demonstrated

- Data Cleaning
- Data Analysis
- SQL
- Python Programming
- Pandas
- Data Visualization
- Power BI
- Dashboard Development
- Business Intelligence

---

## Author

Balu Pinisetti

Aspiring Data Analyst | Python | SQL | Power BI | Data Analytics