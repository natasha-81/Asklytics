
import time
import pandas as pd

import app
from app import generate_sql, validate_sql, execute_sql
from evaluation_dataset import evaluation_data
from reference_queries import reference_queries


def compare_results(generated, reference):
    """
    Compare two SQL result DataFrames.
    Ignores column names and row order.
    Handles small numeric precision differences.
    """

    if generated.shape != reference.shape:
        return False

    # Convert values into comparable strings
    generated_values = generated.values.tolist()
    reference_values = reference.values.tolist()

    def normalize(value):
        if pd.isna(value):
            return None

        if isinstance(value, (int, float)):
            return round(float(value), 4)

        return str(value).strip()

    generated_rows = [
        tuple(normalize(value) for value in row)
        for row in generated_values
    ]

    reference_rows = [
        tuple(normalize(value) for value in row)
        for row in reference_values
    ]

    generated_set = set(generated_rows)
    reference_set = set(reference_rows)

    print("Generated rows:", len(generated_rows))
    print("Reference rows:", len(reference_rows))
    print("Only in generated:", list(generated_set - reference_set)[:10])
    print("Only in reference:", list(reference_set - generated_set)[:10])

    return generated_set == reference_set

# Store evaluation results
results = []

print("\n===================================")
print("       TEXT-TO-SQL EVALUATION")
print("===================================")


# Test every question independently
for item in evaluation_data:

    question = item["question"]
    category = item["category"]
    question_id = item["id"]

    print(f"\nTesting Question {question_id}: {question}")

    # Reset conversation history
    app.conversation_history.clear()

    # Initialize variables
    sql_query = ""
    error_message = ""
    result = pd.DataFrame()
    execution_status = "Failed"
    execution_match = None

    # Start timer
    start_time = time.time()

    try:
        # Step 1: Generate SQL
        time.sleep(5)

        sql_query = generate_sql(question)

        # Step 2: Validate SQL
        sql_query = validate_sql(sql_query)

        # Step 3: Execute generated SQL
        result = execute_sql(sql_query)

        execution_status = "Success"

        # Step 4: Compare with reference SQL
        reference_sql = reference_queries.get(question_id)

        if reference_sql:
            reference_result = execute_sql(reference_sql)

            execution_match = compare_results(result, reference_result)

    except Exception as e:

        error_message = str(e)
        print("ERROR DETAILS:", error_message)

    # Calculate response time
    end_time = time.time()
    response_time = end_time - start_time

    # Store results
    results.append({
        "Question_ID": question_id,
        "Category": category,
        "Question": question,
        "Generated_SQL": sql_query,
        "Execution_Status": execution_status,
        "Execution_Match": execution_match,
        "Response_Time": round(response_time, 3),
        "Rows_Returned": len(result),
        "Error": error_message
    })

    print("Status:", execution_status)
    print("Execution Match:", execution_match)
    print("Response Time:", round(response_time, 3), "seconds")


# Convert results into DataFrame
evaluation_df = pd.DataFrame(results)


# --------------------------------
# Calculate Evaluation Metrics
# --------------------------------

total_questions = len(evaluation_df)

successful_queries = (
    evaluation_df["Execution_Status"] == "Success"
).sum()

failed_queries = total_questions - successful_queries

# SQL execution success rate
valid_sql_rate = (
    successful_queries / total_questions
) * 100 if total_questions > 0 else 0

# Execution error rate
execution_error_rate = (
    failed_queries / total_questions
) * 100 if total_questions > 0 else 0

# Average response time
average_response_time = (
    evaluation_df["Response_Time"].mean()
    if total_questions > 0 else 0
)

# Execution accuracy (only questions with reference SQL)
comparable_results = evaluation_df[
    evaluation_df["Execution_Match"].notna()
]

compared_questions = len(comparable_results)

correct_results = (
    comparable_results["Execution_Match"] == True
).sum()

execution_accuracy = (
    correct_results / compared_questions
) * 100 if compared_questions > 0 else 0


# --------------------------------
# Display Evaluation Summary
# --------------------------------

print("\n===================================")
print("       EVALUATION SUMMARY")
print("===================================")

print("Total Questions:", total_questions)
print("Successful Queries:", successful_queries)
print("Failed Queries:", failed_queries)

print("SQL Execution Success Rate:", round(valid_sql_rate, 2), "%")
print("Execution Error Rate:", round(execution_error_rate, 2), "%")

print("Questions Compared with Reference:", compared_questions)
print("Correct Results:", correct_results)
print("Execution Accuracy:", round(execution_accuracy, 2), "%")

print(
    "Average Response Time:",
    round(average_response_time, 3),
    "seconds"
)


# --------------------------------
# Category-wise Evaluation
# --------------------------------

print("\n===================================")
print("       CATEGORY-WISE RESULTS")
print("===================================")

category_results = evaluation_df.groupby("Category").agg(
    Total_Questions=("Question_ID", "count"),
    Successful=("Execution_Status", lambda x: (x == "Success").sum()),
    Average_Response_Time=("Response_Time", "mean")
)

category_results["Success_Rate"] = (
    category_results["Successful"]
    / category_results["Total_Questions"]
) * 100

print(category_results.round(2))


# --------------------------------
# Save Evaluation Results
# --------------------------------

evaluation_df.to_csv(
    "evaluation_results.csv",
    index=False
)

category_results.to_csv(
    "category_evaluation_results.csv"
)

print("\nDetailed results saved to evaluation_results.csv")
print("Category results saved to category_evaluation_results.csv")

print("\nEvaluation completed!")
