try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    op_choice = input("choose an operator (+, -, *, /): ")

    if op_choice == '+':
        print(a + b)
    elif op_choice == '-':
        print(a - b)
    elif op_choice == '*':
        print(a * b)
    elif op_choice == '/':
        print(a / b)
    else:
        raise ValueError("Unknown operator")
except ValueError as e:
    print(e)
except ZeroDivisionError:
    print("Num 2 should not be Zero")