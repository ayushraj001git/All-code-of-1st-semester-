# Q)  Valid integer keep taking input from user until a valid integer is entered .


# while True:
#     try:
#         check_val = int(input("Enter a Integer :"))
#         print(check_val)
#         break
#     except ValueError:
#         print("Enter a integer Value!!")

# print("CODE IS STILL ALIVE!!")


# Q) Take input an index value and print the value that index of a given list [10,20,30,40,50,60] .
# list = [10, 20, 30, 40, 50, 60]

# while True:
#     try:
#         index = int(input("Enter an index value: "))
#         print(list[index])
#         break
#     except IndexError:
#         print("Index is out of range. Please enter a valid index.")
#     except ValueError:
#         print("Invalid input. Please enter an integer.")



# Simple calculator. Take two numbers and one operator from the user as input and perform calculation handle errors .


try:
    a = float(input("First number: "))
    op = input("Operator (+, -, *, /): ")
    b = float(input("Second number: "))

    if op == "+":
        print(a + b)
    elif op == "-":
        print(a - b)
    elif op == "*":
        print(a * b)
    elif op == "/":
        print("Error: Cannot divide by zero" if b == 0 else a / b)
    else:
        print("Error: Invalid operator")

except ValueError:
    print("Error: Enter numbers only")
