
# 🤖 Asklytics – AI-Powered Text-to-SQL Chatbot

Asklytics is an AI-powered Text-to-SQL application that enables users to interact with relational databases using natural language. Powered by Google's Gemini API, it converts user questions into SQL queries, executes them on a MySQL database, and presents the results through an interactive Streamlit interface.

## 🚀 Features

- **Natural Language to SQL:** Converts plain-English questions into executable MySQL queries using Gemini API.
- **Dynamic Schema Retrieval:** Extracts database tables and column information to generate schema-aware SQL queries.
- **Conversational Context:** Maintains conversation history to understand follow-up questions.
- **SQL Validation:** Validates generated queries and restricts execution to safe SELECT statements.
- **Automatic Error Correction:** Identifies SQL execution errors and attempts to regenerate corrected queries.
- **Interactive Dashboard:** Displays generated SQL queries, execution results, response time, and downloadable CSV files.
- **Query Evaluation:** Evaluates generated SQL against reference queries using a benchmark dataset.

## 🖥️ Application Screenshots

### Asklytics Interface
![Asklytics Homepage](screenshots/asklytics-home.png)

### SQL Generation and Query Results
![Query Results](screenshots/asklytics-results.png)

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Large Language Model | Google Gemini API |
| Database | MySQL |
| Database Connectivity | SQLAlchemy, PyMySQL |
| Data Processing | Pandas |
| Frontend | Streamlit |
| Evaluation | Custom benchmark dataset |

## 🏗️ System Architecture

```text
       User
        |
        v
  Streamlit Interface
        |
        v
  Natural Language Question
        |
        v
     Gemini API
        |
        v
   SQL Generation
        |
        v
    SQL Validation
        |
        v
   MySQL Database
        |
        v
  Query Execution
        |
        v
  Error Correction
        |
        v
  Results & SQL Display
        |
        v
   CSV Download
```

## 📂 Project Structure

```text
Asklytics/
│
├── app.py
├── streamlit_app.py
├── main.py
├── gemini_test.py
├── evaluation_dataset.py
├── reference_queries.py
├── evaluate.py
├── evaluation_results.csv
├── category_evaluation_results.csv
├── importing_csv_files.sql
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/natasha-81/Asklytics.git
cd Asklytics
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a reference.

Add your credentials:

```env
GOOGLE_API_KEY=your_gemini_api_key

DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=text_to_sql
```

**Note:** Never upload your `.env` file or expose API keys and database credentials on GitHub.

### 5. Configure MySQL Database

- Install and start MySQL.
- Create a database named `text_to_sql`.
- Import the required tables and dataset.
- Ensure the database schema matches the application's expected tables and relationships.

### 6. Run the Application

```bash
python -m streamlit run streamlit_app.py
```

The application will open in your browser.

## 📊 Evaluation & Results

Asklytics was evaluated using a custom benchmark dataset containing 20 natural language questions across three difficulty levels.

| Difficulty | Questions | Correct Results |
|---|---:|---:|
| Basic | 5 | 5 |
| Intermediate | 9 | 9 |
| Advanced | 6 | 6 |
| **Total** | **20** | **20** |

### Performance Metrics

| Metric | Result |
|---|---:|
| SQL Execution Success Rate | 100% |
| Execution Accuracy | 100% |
| Failed Queries | 0 |
| Average Response Time | 10.154 seconds |

*Note: Results represent performance on the current 20-question benchmark dataset and do not guarantee accuracy on unseen queries.*


## 🔮 Future Enhancements

- Support for additional database systems.
- Interactive data visualizations and charts.
- Improved handling of complex multi-table queries.
- Query explanation and optimization suggestions.
- Expanded evaluation using larger and more diverse datasets.

## 👩‍💻 Author

**Natasha Singla**

- GitHub: [natasha-81](https://github.com/natasha-81)

---

⭐ If you find this project interesting, consider giving the repository a star!
