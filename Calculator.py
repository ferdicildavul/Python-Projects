def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1 - n2
def multiply(n1, n2):
    return n1 * n2
def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}
def calculator():
    num1 = float(input("Enter first number: "))
    go_on = True
    while go_on:
        for symbol in operations:
            print(symbol)
        operation_symbol = input("Pick an operator: ")
        num2 = float(input("Enter second number: "))
        result= operations[operation_symbol](num1, num2)
        print(f"{num1} {operation_symbol} {num2} = {result}")
        decision=(input(f"Type 'y' to continue calculating with {result}, or type 'n' to start a new calculation:"))
        if decision == "y":
            num1 = result
        else:
            go_on = False
            print("New calculation has been started.")
            calculator()
calculator()