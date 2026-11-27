
# Text2Query
### Natural Language to SQL Application

## 1. Project Overview

Text2Query is an AI-powered application that converts natural-language questions into SQL queries using Google's Gemini API. Users can generate SQL, review or edit the generated queries, validate it, and execute it on a SQLite database.

The project demonstrates how prompt engineering techniques can improve the conversion of natural-language instructions into structured SQL queries.

## 2. Features

- Natural-language to SQL conversion using Gemini AI.
- Three prompt engineering versions.
- Basic, schema-aware, and few-shot prompting.
- Editable SQL before execution.
- SQL validation before database execution.
- SQLite database integration.
- Query results displayed in a tabular format.
- CSV download of query results.
- Restriction of database operations to SELECT queries.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| User Interface | Streamlit |
| AI Integration | Google Gemini API |
| Database | SQLite |
| Data Handling | Pandas |
| SQL Validation | SQLGlot |
| Environment Variables | python-dotenv |

## 4. Database Schema

The application uses a predefined SQLite database containing the following table:

**Table: students**

| Column | Data Type |
|---|---|
| student_id | INTEGER |
| name | TEXT |
| department | TEXT |
| cgpa | REAL |

The database contains sample student records for testing natural-language queries.

## 5. Prompt Engineering Versions

**V1 – Basic Prompt**

Uses a basic instruction to convert a natural-language question into an SQL query.

**V2 – Schema-Aware Prompt**

Includes the database schema and SQL constraints to guide query generation.

**V3 – Few-Shot and Constraint-Based Prompt**

Uses examples and additional instructions to improve query generation and handle unsupported or unsafe requests.

## 6. Project Structure

```text
Text2Query/
│
├── app.py
├── database.py
├── gemini_service.py
├── prompt_engine.py
├── sql_validator.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── prompts/
│
├── data/
│   └── students.db
│
├── screenshots/
│
└── tests/
    └── test_cases.csv
```

## 7. Installation and Setup

### Prerequisites

- Python installed on the system.
- Google Gemini API key.
- Internet connection for Gemini API access.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Text2Query
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure the API Key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace the placeholder with your Google Gemini API key.

### Step 5: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 8. Testing

The application is tested using natural-language inputs covering:

- Basic data retrieval.
- Department-based filtering.
- CGPA-based filtering.
- Sorting.
- Aggregation.
- Empty query results.
- Unsupported department requests.
- Rejection of destructive SQL operations.

Test cases are maintained in `tests/test_cases.csv`.

## 9. Limitations

- Requires an internet connection for Gemini API requests.
- Supports the predefined students database schema.
- Generated SQL should be reviewed before execution.
- Only SELECT queries are permitted.
- Query generation depends on Gemini API availability and response quality.

## 10. Security Considerations

- The Gemini API key is stored in a local `.env` file.
- The `.env` file must not be uploaded to GitHub.
- SQL queries are validated before execution.
- Database execution uses read-only access.
- Non-SELECT operations are rejected.

## 11. Project Status

A working prototype has been implemented with Gemini API integration, prompt engineering versions, SQL validation, SQLite execution, and query result visualization.

---

