from database import create_database
from sql_generator import generate_sql
from security import execute_safe_query
from logger import log_query

from rich.console import Console
from rich.table import Table

console = Console()


# Display query results in a formatted table
def display_results(columns, rows):
    table = Table(
        title="QUERY RESULTS",
        show_header=True,
        header_style="bold cyan"
    )

    for column in columns:
        table.add_column(str(column))

    for row in rows:
        table.add_row(*[str(value) for value in row])

    console.print(table)


# Display help instructions
def show_help():
    console.print("\n[bold cyan]AVAILABLE COMMANDS[/bold cyan]")

    examples = [
        "Show all employees",
        "Find employees earning above 50000",
        "Show employees earning below 40000",
        "Show IT employees",
        "Find the highest paid employee",
        "Find the lowest paid employee",
        "Count employees"
    ]

    for number, example in enumerate(examples, start=1):
        console.print(f"[yellow]{number}.[/yellow] {example}")


# Main application
def main():
    # Initialize database
    create_database()

    # Fixed Banner
    console.print()
    console.print("=" * 40, style="bold cyan")
    console.print("         TEXT-TO-SQL ASSISTANT", style="bold cyan")
    console.print("=" * 40, style="bold cyan")

    console.print(
        "[green]Welcome! Ask questions about your company database.[/green]"
    )

    console.print(
        "[yellow]Type 'help' for examples or 'exit' to quit.[/yellow]"
    )

    # Continuous user interaction
    while True:
        user_input = console.input(
            "\n[bold white]Enter your question: [/bold white]"
        ).strip()

        # Empty input handling
        if not user_input:
            console.print("[red]Please enter a valid question.[/red]")
            continue

        # Exit application
        if user_input.lower() == "exit":
            console.print(
                "\n[bold green]Thank you for using Text-to-SQL Assistant![/bold green]"
            )
            break

        # Help command
        if user_input.lower() == "help":
            show_help()
            continue

        # Generate SQL query
        result = generate_sql(user_input)

        if result is None:
            console.print(
                "[red]Sorry! I could not understand your question.[/red]"
            )

            log_query(
                user_input,
                "NOT GENERATED",
                "FAILED"
            )
            continue

        # Separate SQL and parameters
        if isinstance(result, tuple):
            sql, parameters = result
        else:
            sql = result
            parameters = ()

        # Display generated SQL
        console.print("\n[bold blue]GENERATED SQL[/bold blue]")
        console.print(sql)

        # Execute query through security module
        query_result, status = execute_safe_query(sql, parameters)

        if query_result is not None:
            columns, rows = query_result

            console.print(
                "\n[bold green]Query executed successfully![/bold green]"
            )

            if rows:
                display_results(columns, rows)
            else:
                console.print("[yellow]No records found.[/yellow]")

            log_query(
                user_input,
                sql,
                "SUCCESS"
            )

        else:
            console.print(
                f"\n[bold red]Query blocked or failed: {status}[/bold red]"
            )

            log_query(
                user_input,
                sql,
                f"BLOCKED/FAILED: {status}"
            )


# Application entry point
if __name__ == "__main__":
    main()