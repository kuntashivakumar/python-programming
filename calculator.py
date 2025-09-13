# Simple Calculator with Validation for Choice

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x / y

def modulus(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x % y

def percentage(x, y):
    return (x / 100) * y

while True:
    print("\nSelect operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Modulus (x % y)")
    print("6. Percentage (x% of y)")

    choice = input("Enter choice (1/2/3/4/5/6): ")

    if choice not in ('1', '2', '3', '4', '5', '6'):
        print("Invalid choice. Please select a number between 1 and 6.")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        continue

    if choice == '1':
        print(f"{num1} + {num2} = {add(num1, num2)}")
    elif choice == '2':
        print(f"{num1} - {num2} = {subtract(num1, num2)}")
    elif choice == '3':
        print(f"{num1} * {num2} = {multiply(num1, num2)}")
    elif choice == '4':
        print(f"{num1} / {num2} = {divide(num1, num2)}")
    elif choice == '5':
        print(f"{num1} % {num2} = {modulus(num1, num2)}")
    elif choice == '6':
        print(f"{num1}% of {num2} = {percentage(num1, num2)}")

    next_calc = input("\nDo another calculation? (yes/no): ")
    if next_calc.lower() != 'yes':
        print("Goodbye! 👋")
        break