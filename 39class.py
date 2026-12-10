# Simple calculator. Take two numbers and one operator from the user as input and perform calculation handle errors , without using try and except blocksand use raise keyboard.
a = input("First number: ")
if not a.replace('.', '', 1).isdigit():
    raise ValueError("Error: Enter numbers only")
else:
    b = input("Second number: ")
    if not b.replace('.', '', 1).isdigit():
        raise ValueError("Error: Enter numbers only")
    else:
        operator = input("Operator (+, -, *, /): ")
        if operator == '+':
            print(float(a) + float(b))
        elif operator == '-':
            print(float(a) - float(b))
        elif operator == '*':
            print(float(a) * float(b))
        elif operator == '/':
            if float(b) == 0:
                raise ValueError("Error: Division by zero is not allowed")
            else:
                print(float(a) / float(b))
        else:
            raise ValueError("Error: Invalid operator")