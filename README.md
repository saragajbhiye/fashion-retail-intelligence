# Maison Metrics — Fashion Retail Intelligence  

  [**View Live Maison Metrics Dashboard**](https://fashion-retail-intelligence-zstzqekxdg9u3397xshl2x.streamlit.app/)
  
An interactive fashion retail analytics dashboard built with Python, SQL, Streamlit, and Plotly to explore sales performance and support business decisions.

## Project Overview

Maison Metrics analyzes 10,000 synthetic fashion retail sales records to track revenue, order volume, average order value, monthly trends, and category performance.

## Dashboard Features

- Total revenue, orders, and average order value
- Monthly revenue trends
- Revenue breakdown by product category
- Interactive dashboard visualizations
- SQLite database integration

## Technology Stack

- Python
- SQL / SQLite
- Pandas
- Streamlit
- Plotly

## Business Insights

- Handbags generated the highest revenue among the categories.
- Shoes were the second-highest revenue category.
- Monthly revenue fluctuated throughout the year.

All data is synthetic and intended for demonstration purposes.

## Project Structure

- `app.py` — Dashboard application
- `generate_data.py` — Synthetic data generation
- `fashion_sales.csv` — Sales dataset
- `retail.db` — SQLite database
- `requirements.txt` — Python dependencies

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch the dashboard:

```bash
python -m streamlit run app.py
```

## Skills Demonstrated

Data analysis, SQL querying, data visualization, KPI reporting, business intelligence, and dashboard development.
