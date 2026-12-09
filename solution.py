import art
print(art.logo)

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2


def calculator(f_number):

    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide
    }
    for i in operations:
        print(i)
    op_symbol = input("pick an operation : ")

    s_number = int(input("what is your second number? : "))

    result = 0

    if op_symbol == "+":
        result = add(f_number, s_number)
    elif op_symbol == "-":
        result = subtract(f_number, s_number)
    elif op_symbol == "*":
        result = multiply(f_number, s_number)
    elif op_symbol == "/":
        result = divide(f_number, s_number)

    if result != 0:
        print(f"{f_number}{op_symbol}{s_number}={result}")
    else:
        print("Invalid operation")

    print(f"type 'y' to continue calculating with {result} or 'n' to stop")
    yesno = input()

    if yesno == "y":
        calculator(result)
    else:
        print(result)


f_number = int(input("what is your number? : "))
calculator(f_number)