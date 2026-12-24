
import streamlit as st
import pandas as pd
import time
import app

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Asklytics | AI Data Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp {
    background-color: #f7f8fc;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stSidebar"] * {
    color: white;
}

.main-title {
    font-size: 38px;
    font-weight: 750;
    color: #172554;
    margin-bottom: 5px;
}

.subtitle {
    font-size: 16px;
    color: #64748b;
    margin-bottom: 25px;
}

.welcome-card {
    background-color: white;
    padding: 25px;
    border-radius: 14px;
    border: 1px solid #e5e7eb;
    margin-bottom: 20px;
}

div[data-testid="stChatMessage"] {
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []

if "total_queries" not in st.session_state:
    st.session_state.total_queries = 0


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("# 🤖 Asklytics")
    st.caption("Your AI-Powered Data Assistant")

    st.divider()

    st.markdown("### Database Information")
    st.write("**Database:** text_to_sql")
    st.write("**Engine:** MySQL")
    st.write("**AI Model:** Gemini")

    st.divider()

    st.markdown("### Try asking")

    examples = [
        "What are the total sales?",
        "Show sales by category",
        "Which region has the highest sales?",
        "Show the top 5 customers by sales",
        "What is the average profit?"
    ]

    for question in examples:
        if st.button(question, use_container_width=True):
            st.session_state.pending_question = question

    st.divider()

    st.metric("Total Queries", st.session_state.total_queries)

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.conversation_history = []
        app.conversation_history = []
        st.session_state.total_queries = 0
        st.rerun()


# ---------------- MAIN PAGE ----------------

st.markdown(
    '<div class="main-title">Welcome to Asklytics 👋</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Ask questions. Get SQL. Discover insights.</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="welcome-card">
    <h3>Explore your data using natural language</h3>
    <p>
        Asklytics converts your questions into SQL queries,
        executes them on your database, and presents the results
        in an easy-to-understand format.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------- DISPLAY CHAT HISTORY ----------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant":

            if message.get("sql"):
                with st.expander("View Generated SQL"):
                    st.code(message["sql"], language="sql")

            if message.get("data") is not None:
                st.dataframe(
                    message["data"],
                    use_container_width=True
                )


# ---------------- CHAT INPUT ----------------

question = st.chat_input("Ask something about your data...")

if "pending_question" in st.session_state:
    question = st.session_state.pop("pending_question")


# ---------------- PROCESS QUESTION ----------------

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        try:
            with st.spinner("Asklytics is analysing your question..."):

                start_time = time.time()

                # Restore conversation context
                app.conversation_history = (
                    st.session_state.conversation_history.copy()
                )

                # Generate SQL
                sql_query = app.generate_sql(question)

                # Execute SQL with automatic correction
                result = app.execute_with_correction(
                    question,
                    sql_query
                )

                # Handle tuple return, if applicable
                if isinstance(result, tuple):
                    result = result[0]

                response_time = round(time.time() - start_time, 2)

            if isinstance(result, pd.DataFrame):

                st.success("Query executed successfully!")

                col1, col2 = st.columns(2)

                with col1:
                    st.metric("Rows Retrieved", len(result))

                with col2:
                    st.metric("Response Time", f"{response_time} sec")

                with st.expander("View Generated SQL"):
                    st.code(sql_query, language="sql")

                st.markdown("### Query Results")

                st.dataframe(
                    result,
                    use_container_width=True
                )

                # CSV download
                csv = result.to_csv(index=False).encode("utf-8")

                st.download_button(
                    label="⬇️ Download Results as CSV",
                    data=csv,
                    file_name="asklytics_results.csv",
                    mime="text/csv"
                )

                response_text = (
                    f"Your query was executed successfully. "
                    f"I retrieved {len(result)} rows in "
                    f"{response_time} seconds."
                )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response_text,
                    "sql": sql_query,
                    "data": result
                })

                # Save context for follow-up questions
                st.session_state.conversation_history.append(
                    f"User question: {question}\nGenerated SQL: {sql_query}"
                )

                st.session_state.total_queries += 1

            else:
                st.warning("The query did not return a valid DataFrame.")

        except Exception as e:

            error_message = f"Something went wrong: {str(e)}"

            st.error(error_message)

            st.session_state.messages.append({
                "role": "assistant",
                "content": error_message
            })

    st.rerun()

