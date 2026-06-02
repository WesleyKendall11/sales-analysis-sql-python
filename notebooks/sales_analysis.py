import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px

# Create sample sales data
data = {
    'order_id': [1,2,3,4,5,6,7,8,9,10,11,12],
    'order_date': pd.date_range(start='2025-01-01', periods=12),
    'product': ['Laptop','Mouse','Keyboard','Monitor','Laptop','Mouse','Headphones','Monitor','Laptop','Keyboard','Mouse','Laptop'],
    'quantity': [1,3,2,1,2,4,2,1,1,3,2,1],
    'unit_price': [1200,25,45,300,1150,30,80,290,1250,48,28,1180],
    'customer_id': [101,102,103,101,104,102,105,103,101,106,102,107]
}

df = pd.DataFrame(data)

# Save to SQLite database
engine = create_engine('sqlite:///sales_data.db')
df.to_sql('sales', engine, if_exists='replace', index=False)

print("✅ Sample data loaded successfully!")

# === SQL Query through Python ===
query = """
SELECT 
    product,
    SUM(quantity * unit_price) as total_revenue,
    COUNT(order_id) as total_orders,
    ROUND(AVG(quantity * unit_price), 2) as avg_order_value,
    ROUND(SUM(quantity * unit_price) * 100.0 / SUM(SUM(quantity * unit_price)) OVER (), 2) as revenue_percentage
FROM sales
GROUP BY product
ORDER BY total_revenue DESC;
"""

result = pd.read_sql(query, engine)
print("\n=== Top Products by Revenue ===")
print(result)

# Interactive Chart
fig = px.bar(result, x='product', y='total_revenue', 
             title='Revenue by Product (2025)',
             labels={'total_revenue': 'Total Revenue (ZAR)'},
             text='total_revenue')
fig.show()
