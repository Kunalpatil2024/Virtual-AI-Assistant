"""A small calculator for the four basic arithmetic operations."""


def calculate(first_number, operator, second_number):
    """Calculate a result or raise an error for invalid operations."""
    if operator == "+":
        return first_number + second_number
    if operator == "-":
        return first_number - second_number
    if operator == "*":
        return first_number * second_number
    if operator == "/":
        if second_number == 0:
            raise ZeroDivisionError("Division by zero is not allowed.")
        return first_number / second_number
    raise ValueError("Choose one of these operators: +, -, *, /.")


def run_calculator(input_fn=None, output_fn=None):
    """Prompt for two numbers and an operator, then display the result."""
    if input_fn is None:
        input_fn = input
    if output_fn is None:
        output_fn = print

    output_fn("\nCalculator: addition (+), subtraction (-), multiplication (*) or division (/).")
    try:
        first_number = float(input_fn("Enter the first number: "))
        operator = input_fn("Enter an operator (+, -, *, /): ").strip()
        second_number = float(input_fn("Enter the second number: "))
        result = calculate(first_number, operator, second_number)
    except ZeroDivisionError as error:
        output_fn("Calculation error: {} Please try again.".format(error))
        return
    except ValueError as error:
        output_fn("Invalid input: {} Please try again.".format(error))
        return

    output_fn("Result: {}".format(format(result, "g")))
