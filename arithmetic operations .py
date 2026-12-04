try:
    a = float(input("Enter first number: "))
    op = input("Enter operator (+, -, *, /): ").strip()
    b = float(input("Enter second number: "))

    if op == "+":
        print("Answer:", a + b)
    elif op == "-":
        print("Answer:", a - b)
    elif op == "*":
        print("Answer:", a * b)
    elif op == "/":
        if b == 0:
            print("Error: cannot divide by zero.")
        else:
            print("Answer:", a / b)
    else:
        print("Error: invalid operator.")
except ValueError:
    print("Error: please enter valid numbers.")
