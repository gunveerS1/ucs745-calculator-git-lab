"""Simple command-line calculator (UCS745 Lab - Q1)."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return float("nan")
    return a / b


def power(a, b):
    return a ** b


OPERATIONS = {"+": add, "-": subtract, "*": multiply, "/": divide, "^": power}


def calculate(a, op, b):
    if op not in OPERATIONS:
        raise ValueError(f"Unsupported operator: {op}")
    return OPERATIONS[op](a, b)


def main():
    print("Simple Calculator")
    a = float(input("First number: "))
    op = input("Operator (+ - * / ^): ").strip()
    b = float(input("Second number: "))
    print("Result:", calculate(a, op, b))


if __name__ == "__main__":
    main()
