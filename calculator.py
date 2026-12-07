"""Simple CLI Calculator - Synent Technologies Internship, Task 1."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


OPERATIONS = {
    "1": ("Addition", add, "+"),
    "2": ("Subtraction", subtract, "-"),
    "3": ("Multiplication", multiply, "*"),
    "4": ("Division", divide, "/"),
}


def get_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def show_menu():
    print("\n===== Simple Calculator =====")
    for key, (name, _, _) in OPERATIONS.items():
        print(f"{key}. {name}")
    print("5. Exit")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "5":
            print("Goodbye!")
            break

        if choice not in OPERATIONS:
            print("Invalid choice. Please select 1-5.")
            continue

        name, func, symbol = OPERATIONS[choice]
        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")

        try:
            result = func(a, b)
            print(f"Result: {a:g} {symbol} {b:g} = {result:g}")
        except ZeroDivisionError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
