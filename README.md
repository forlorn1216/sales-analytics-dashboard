# Sales Analytics Dashboard

An interactive sales analytics dashboard built with Python, Pandas, and Streamlit. The project performs exploratory data analysis on sales, profit, customers, products, regions, categories, discounts, and shipping performance.

## Features

- Interactive filtering by region, segment, and category
- Total sales, total profit, profit margin, and quantity KPIs
- Monthly sales and profit analysis
- Sales and profit by category
- Sales and profit by region
- Average shipping time by shipping mode
- Top 10 customers by sales
- Top 10 products by sales
- Profit margin analysis for customers and products
- Discount vs. average profit analysis

## Key Findings

- East had the highest regional sales and total profit.
- West had the highest regional profit margin.
- Household Items generated the highest total profit among categories.
- Fast Food had the highest category profit margin.
- Higher discounts were associated with lower average profit.
- Monthly sales and profit remained relatively stable throughout the year.
- Sales and profit did not always have the same leader across different dimensions.

## Tech Stack

- Python
- Pandas
- Streamlit
- Jupyter Notebook
- Matplotlib

## Project Structure

sales-analytics-dashboard/
├── app.py
├── data/
│   └── store_sales_data.csv
├── notebooks/
│   └── EDA.ipynb
├── requirements.txt
├── README.md
└── .gitignore

## How to Run

Clone the repository:

git clone git@github.com:forlorn1216/sales-analytics-dashboard.git
cd sales-analytics-dashboard

Install the dependencies:

pip install -r requirements.txt

Run the Streamlit dashboard:

streamlit run app.py

The dashboard will open in your browser.

## Project Workflow

The project follows this workflow:

1. Data loading and cleaning
2. Exploratory data analysis
3. Aggregation and business analysis
4. Identification of trends and relationships
5. Interactive dashboard development using Streamlit
