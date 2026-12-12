
from datetime import datetime

def log_query(user_input, sql_query, status):

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("query_logs.txt", "a", encoding="utf-8") as file:

        file.write("\n" + "=" * 50 + "\n")
        file.write(f"Timestamp: {timestamp}\n")
        file.write(f"User Question: {user_input}\n")
        file.write(f"Generated SQL: {sql_query}\n")
        file.write(f"Execution Status: {status}\n")

    print("Query logged successfully!")
