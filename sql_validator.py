
import sqlglot
from sqlglot import exp


def validate_sql(query):
    if not query or not query.strip():
        return False, "SQL query is empty."

    try:
        statements = sqlglot.parse(query, read="sqlite")

        if len(statements) != 1 or statements[0] is None:
            return False, "Only one SQL statement is allowed."

        statement = statements[0]

        if not isinstance(statement, exp.Query):
            return False, "Only SELECT queries are allowed."

        if isinstance(statement, exp.With):
            return False, "WITH queries are not supported."

        allowed_tables = {"students"}

        for table in statement.find_all(exp.Table):
            if table.name.lower() not in allowed_tables:
                return False, f"Table not allowed: {table.name}"

            if table.db or table.catalog:
                return False, "External database references are not allowed."

        allowed_columns = {
            "student_id", "name", "department", "cgpa"
        }

        for column in statement.find_all(exp.Column):
            if column.name != "*" and column.name.lower() not in allowed_columns:
                return False, f"Column not allowed: {column.name}"

        return True, "SQL query passed validation."

    except Exception as error:
        return False, f"Invalid SQL syntax: {error}"
