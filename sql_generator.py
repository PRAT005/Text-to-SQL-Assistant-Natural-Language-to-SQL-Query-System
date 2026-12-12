
import re

def generate_sql(user_input):

    query = user_input.lower().strip()

    # 1. Display all employees
    if "all employees" in query or "show employees" in query:
        return "SELECT * FROM employees"

    # 2. Employees earning above a specific salary
    match = re.search(r"(?:above|greater than|more than)\s+(\d+)", query)

    if match:
        salary = int(match.group(1))
        return "SELECT * FROM employees WHERE salary > ? ", (salary,)

    # 3. Employees earning below a specific salary
    match = re.search(r"(?:below|less than)\s+(\d+)", query)

    if match:
        salary = int(match.group(1))
        return "SELECT * FROM employees WHERE salary < ?", (salary,)

    # 4. Search employees by department
    departments = ["IT", "HR", "Finance", "Marketing"]

    for department in departments:
        if department.lower() in query:
            return (
                "SELECT * FROM employees WHERE department = ?",
                (department,)
            )

    # 5. Find highest-paid employee
    if "highest salary" in query or "highest paid" in query:
        return """
            SELECT * FROM employees
            ORDER BY salary DESC LIMIT 1
        """

    # 6. Find lowest-paid employee
    if "lowest salary" in query or "lowest paid" in query:
        return """
            SELECT * FROM employees
            ORDER BY salary ASC LIMIT 1
        """

    # 7. Count employees
    if "count employees" in query or "total employees" in query:
        return "SELECT COUNT(*) AS total_employees FROM employees"

    return None
