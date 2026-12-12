
import sqlite3
import sqlparse

ALLOWED_COMMANDS = {"SELECT"}

def validate_query(sql):

    if not isinstance(sql, str) or not sql.strip():
        return False, "Empty SQL query"

    try:
        statements = [
            statement
            for statement in sqlparse.parse(sql)
            if str(statement).strip()
        ]

        if len(statements) != 1:
            return False, "Multiple SQL statements are not allowed"

        statement = statements[0]
        tokens = [
            token
            for token in statement.tokens
            if not token.is_whitespace
            and token.ttype not in sqlparse.tokens.Comment
        ]

        if not tokens:
            return False, "Empty SQL query"

        first_token = tokens[0]

        if first_token.ttype not in sqlparse.tokens.Keyword:
            return False, "Invalid SQL command"

        command = first_token.value.upper()

        if command not in ALLOWED_COMMANDS:
            return False, "Only SELECT queries are allowed"

        forbidden = {
            "INSERT", "UPDATE", "DELETE", "DROP",
            "ALTER", "CREATE", "REPLACE", "ATTACH",
            "DETACH", "PRAGMA"
        }

        for token in statement.flatten():
            if token.ttype in sqlparse.tokens.Keyword:
                if token.value.upper() in forbidden:
                    return False, "Restricted SQL operation detected"

        return True, "Query is safe"

    except Exception:
        return False, "Query validation failed"


def execute_safe_query(sql, parameters=()):

    is_valid, message = validate_query(sql)

    if not is_valid:
        return None, message

    try:
        conn = sqlite3.connect(
            "file:company.db?mode=ro",
            uri=True
        )

        try:
            conn.set_authorizer(read_only_authorizer)

            cursor = conn.cursor()
            cursor.execute(sql, parameters)

            if cursor.description is None:
                return None, "Query did not return results"

            columns = [col[0] for col in cursor.description]
            rows = cursor.fetchall()

            return (columns, rows), "Query executed successfully"

        finally:
            conn.close()

    except sqlite3.Error:
        return None, "Database rejected the query"


def read_only_authorizer(action, arg1, arg2, database, trigger):
    allowed_actions = {
        sqlite3.SQLITE_SELECT,
        sqlite3.SQLITE_READ,
        sqlite3.SQLITE_FUNCTION
    }

    if action in allowed_actions:
        return sqlite3.SQLITE_OK

    return sqlite3.SQLITE_DENY
