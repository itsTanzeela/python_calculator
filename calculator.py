print("__Simple Calculator__")

while True:
    num1 = float(input("Enter First Number: "))
    num2 = float(input("Enter Second Number: "))
    operation = input("Select Operator (+, -, *, /, **, %, exit): ")

    if operation == "+":
        print("Result of Addition is:", num1 + num2)
    elif operation == "-":
        print("Result of Subtraction is:", num1 - num2)
    elif operation == "*":
        print("Result of Multiplication is:", num1 * num2)
    elif operation == "**":
        print("Result:", num1 ** num2)
    elif operation == "%":
        print("Result:", num1 % num2)
    elif operation == "/":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Number cannot be divided by zero")
    elif operation.lower() == "exit":
        print("Calculator Closed")
        break
    else:
        print("Invalid Operation")