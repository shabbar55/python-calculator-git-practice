def calculate(a, b, operation):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b
    else:
        raise ValueError("Unknown operation.")


def main():
    print("Simple Python Calculator")
    try:
        a = float(input("First number: "))
        operation = input("Operation (+, -, *, /): ")
        b = float(input("Second number: "))
        print("Result:", calculate(a, b, operation))
    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
