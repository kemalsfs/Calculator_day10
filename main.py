def summation(n1, n2):
    return n1 + n2


def subtraction(n1, n2):
    return n1 - n2


def multiplication(n1, n2):
    return n1 * n2


def dividing(n1, n2):
    return n1 / n2


calculator_open = True
same = "n"
result = 0
number1 = 0

while calculator_open:
    if same == "n":
        number1 = int(input("What's the first number:  "))
    elif same == "y":
        number1 = result
    else:
        print(f"You entered invalid command, first number will be considered {result}.")
    print("+\n-\n*\n/")
    operation = input("Type the symbol of operation you would like to perform: ")

    if operation == "+":
        number2 = int(input("What's the second number you want to sum up:  "))
        result = summation(number1, number2)
        same = input(f"{result}\nType 'y' to continue calculating with {result} or type 'n' to do a new calculation:  ")
    elif operation == "-":
        number2 = int(input("What's the second number you want to subtract:  "))
        result = subtraction(number1, number2)
        same = input(f"{result}\nType 'y' to continue calculating with {result} or type 'n' to do a new calculation:  ")
    elif operation == "*":
        number2 = int(input("What's the second number you want to multiply:  "))
        result = multiplication(number1, number2)
        same = input(f"{result}\nType 'y' to continue calculating with {result} or type 'n' to do a new calculation:  ")
    elif operation == "/":
        number2 = int(input("What's the second number you want to divide by:  "))
        result = dividing(number1, number2)
        same = input(f"{result}\nType 'y' to continue calculating with {result} or type 'n' to do a new calculation:  ")
    else:
        print("Invalid command.")
