import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

# Get Gemini API key
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env")

# Initialize Gemini
client = genai.Client(api_key=api_key)

# Test prompt
prompt = """
You are a Text-to-SQL assistant.

Convert the following question into a MySQL query:

Question: Show the top 5 customers by total sales.

Database schema:

customers(id, customer_name, segment, country, city, state,
postal_code, region)

orders(id, order_date, ship_date, ship_mode, customer_id)

products(id, category, sub_category, product_name)

sales(sales, quantity, discount, profit, product_id, order_id)

Return only the SQL query.
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

print("\nGenerated SQL:")
print(response.text)