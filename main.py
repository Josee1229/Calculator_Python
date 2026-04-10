import calc_logo

print(calc_logo.logo)

def add(n1,n2):
    try:
        return n1+n2
    except TypeError as e:
        return 'Infinity'

def subtract(n1,n2):
    try:
        return n1 - n2
    except TypeError as e:
        return 'Infinity'

def multiply(n1,n2):
    try:
        return n1 * n2
    except TypeError as e:
        return 'Infinity'

def divide(n1,n2):
    try:
        return n1/n2
    except ZeroDivisionError:
        return 'Infinity'

operations = {
    '+': add,
    '-': subtract,
    '*': multiply,
    '/': divide
}

def calculator():
    should_accumulate = True
    num1 = float(input("Enter the first number: "))
    while should_accumulate:
        for symbol in operations:
            print(symbol)
        operator = input('Pick an operation:  ')
        num2 = float(input("Enter the second number: "))
        answer = operations[operator](num1, num2)
        print(f"{num1} {operator} {num2} =",answer)

        choice = input(f"Type 'y' to continue calculating with {answer}, or type 'n' to start a new calcualtion.")

        if choice == 'y':
            num1 = answer
        elif choice == 'n':
            should_accumulate = False
            print('\n' * 20)
            calculator()


calculator()