
import os
import re
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from google import genai
from sqlalchemy import create_engine, URL, text

# --------------------------------
# 1. Load environment variables
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

# --------------------------------
# 2. Connect to MySQL
# --------------------------------

connection_string = URL.create(
    "mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(connection_string)

# --------------------------------
# 3. Initialize Gemini
# --------------------------------

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

# --------------------------------
# 4. Dynamically retrieve schema
# --------------------------------

def get_database_schema():

    from sqlalchemy import inspect

    inspector = inspect(engine)

    schema_info = ""

    tables = inspector.get_table_names()

    for table in tables:

        columns = inspector.get_columns(table)

        schema_info += f"\nTable: {table}\n"
        schema_info += "Columns:\n"

        for column in columns:
            schema_info += f"- {column['name']} ({column['type']})\n"

    return schema_info

# --------------------------------
# 5. Generate SQL using Gemini
# --------------------------------


def generate_sql(question):
    schema = get_database_schema()

    history = "\n".join(conversation_history)

    prompt = f"""
    You are an expert MySQL Text-to-SQL assistant.

    Convert the user's question into a valid MySQL SELECT query.

    Database schema:
    {schema}

    Previous conversation:
    {history}

    Current user question:
    {question}

    Rules:
    - Understand follow-up questions using conversation history.
    - Generate only MySQL SELECT queries.
    - Use correct table and column names.
    - Use appropriate JOINs.
    - Do not generate INSERT, UPDATE, DELETE or DROP.
    - Return only SQL without explanations.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    sql_query = response.text.strip()

    sql_query = re.sub(r"^```sql\s*", "", sql_query, flags=re.I)
    sql_query = re.sub(r"^```\s*", "", sql_query)
    sql_query = re.sub(r"\s*```$", "", sql_query)

    return sql_query.strip()


#error detection and correction
def correct_sql(question, failed_sql, error_message):
    schema = get_database_schema()

    prompt = f"""
    You are an expert MySQL SQL debugging assistant.

    The following SQL query failed.

    Original user question:
    {question}

    Failed SQL query:
    {failed_sql}

    Database error:
    {error_message}

    Database schema:
    {schema}

    Instructions:
    - Identify and fix the SQL error.
    - Return only one valid MySQL SELECT query.
    - Use only existing table and column names.
    - Preserve the original question's intent.
    - Do not generate INSERT, UPDATE, DELETE or DROP.
    - Do not include explanations or markdown.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    corrected_query = response.text.strip()

    corrected_query = re.sub(
        r"^```sql\s*", "", corrected_query, flags=re.I
    )
    corrected_query = re.sub(r"^```\s*", "", corrected_query)
    corrected_query = re.sub(r"\s*```$", "", corrected_query)

    return corrected_query.strip()


# --------------------------------
# 6. Validate generated SQL
# --------------------------------

def validate_sql(query):

    query = query.strip()

    # Allow only a single SELECT statement
    if ";" in query.rstrip(";"):
        raise ValueError("Multiple SQL statements are not allowed.")

    query = query.rstrip(";").strip()

    if not re.match(r"^SELECT\b", query, re.I):
        raise ValueError("Only SELECT queries are allowed.")

    blocked = r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|TRUNCATE|CREATE|REPLACE|GRANT|REVOKE|CALL|INTO|OUTFILE|DUMPFILE)\b"

    if re.search(blocked, query, re.I):
        raise ValueError("Unsafe SQL operation detected.")

    return query


# --------------------------------
# 7. Execute SQL and display result
# --------------------------------

def execute_sql(query):

    with engine.connect() as connection:
        df = pd.read_sql(text(query), connection)

    return df



def execute_with_correction(question, sql_query, max_attempts=2):

    for attempt in range(max_attempts + 1):

        try:
            # Validate the SQL before execution
            sql_query = validate_sql(sql_query)

            print("\nSQL Query:")
            print(sql_query)

            # Execute the query
            result = execute_sql(sql_query)

            return result

        except Exception as e:

            print("\nSQL Error:", e)

            if attempt == max_attempts:
                print("\nMaximum correction attempts reached.")
                raise

            print("\nAttempting automatic SQL correction...")

            sql_query = correct_sql(
                question,
                sql_query,
                str(e)
            )

            print("\nCorrected SQL generated!")


# --------------------------------
# 8. Main chatbot loop
# --------------------------------
conversation_history = []
if __name__ == "__main__":

    print("\n===================================")
    print("       TEXT-TO-SQL CHATBOT")
    print("===================================")


    while True:

        question = input("\nAsk your question (or type 'exit'): ")

        if question.lower() == "exit":
            print("Chatbot closed.")
        break

    try:
        sql_query = generate_sql(question)

        print("\nGenerated SQL:")
        print(sql_query)

        result = execute_with_correction(question, sql_query)
        conversation_history.append(f"User: {question}")
        conversation_history.append(f"SQL: {sql_query}")

        print("\nQuery Results:")
        print(result.to_string(index=False))

    except Exception as e:
        print("\nError:", e)
