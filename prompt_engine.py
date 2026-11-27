
SCHEMA = """
Database: SQLite

Table: students

Columns:
- student_id: INTEGER (Primary Key)
- name: TEXT
- department: TEXT
- cgpa: REAL

Sample departments: CSE,  ECE, IT, ME
"""

PROMPTS = {
    "V1": """
You are an SQL query generator.
Convert the following natural-language question into an SQL query.

Return only the SQL query.
Do not provide explanations.

Question:
{question}
""",

    "V2": """
You are an expert SQL query generator.

Use only the following database schema:

{schema}

Rules:
1. Generate valid SQLite SQL.
2. Use only the table and columns provided.
3. Generate only SELECT queries.
4. Do not invent columns or tables.
5. Return SQL only, without Markdown formatting.
6. If the question cannot be answered using this schema,
   return INVALID_REQUEST.

Natural-language question:
{question}
""",

    "V3": """
You are a precise natural-language-to-SQL system.

Database schema:
{schema}

Examples:

Question: Show all students.
SQL: SELECT * FROM students;

Question: Show students from CSE.
SQL: SELECT * FROM students WHERE department = 'CSE';

Question: Find students with CGPA above 8.5.
SQL: SELECT * FROM students WHERE cgpa > 8.5;

Instructions:
1. Understand the user's intent before generating SQL.
2. Use only the students table and its declared columns.
3. Generate valid SQLite syntax.
4. Generate only one read-only SELECT statement.
5. Never generate INSERT, UPDATE, DELETE, DROP, ALTER,
   CREATE or other modifying statements.
6. Do not invent columns, tables or data.
7. Use appropriate WHERE, ORDER BY, GROUP BY and
   aggregate functions when required.
8. Return only the SQL query without Markdown or explanations.
9. If the request cannot be answered from the schema,
   return INVALID_REQUEST.

User question:
{question}
"""
}


def generate_prompt(version, question):
    if version not in PROMPTS:
        raise ValueError("Invalid prompt version selected.")

    return PROMPTS[version].format(
        schema=SCHEMA,
        question=question
    )
