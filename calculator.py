"""Command-line interface for the calculator."""
# Simple Calculator with addition, subtraction, multiplication and division functionality

from operations.arithmetic import addition, subtraction, multiplication, division

def main():
    """Run the calculator command-line interface."""
    #taking inputs
    x = float(input("Enter num1: "))
    operator = input("Select operator (+, -, *, /): ")
    y = float(input("Enter num2: "))

    #calling relevant operationality
    result = 0
    if operator == '+':
        result = addition(x, y)
    elif operator == '-':
        result = subtraction(x, y)
    elif operator == '*':
        result = multiplication(x, y)
    elif operator == '/':
        result = division(x, y)

    print(f"Result: {result}\n")
