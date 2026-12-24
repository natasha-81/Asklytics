import os
from pathlib import Path
from dotenv import load_dotenv

import pandas as pd
from sqlalchemy import create_engine, URL, text

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

# Database connection
connection_string = URL.create(
    "mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(connection_string)

# Test SQL query
query = """
SELECT
    c.customer_name,
    p.category,
    SUM(s.sales) AS total_sales,
    SUM(s.profit) AS total_profit
FROM sales s
JOIN orders o ON s.order_id = o.id
JOIN customers c ON o.customer_id = c.id
JOIN products p ON s.product_id = p.id
GROUP BY c.customer_name, p.category
LIMIT 10;
"""

# Execute query and display results
with engine.connect() as connection:
    df = pd.read_sql(text(query), connection)

print("\nQuery Results:")
print(df.to_string(index=False))