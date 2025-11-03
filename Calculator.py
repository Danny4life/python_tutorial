
while True:

    print("Welcome to Python Calculator!")
    print("Select an operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    def add(a, b):
        print(a + b)

    def subtract(a, b):
        print(a - b)

    def multiply(a, b):
        print(a * b)

    def divide(a, b):
        print(a / b)


    choice = input("Enter Choice (1/2/3/4): ")
    firstNumber = int(input("Enter First Number: "))
    secondNumber = int(input("Enter Second Number: "))



    if choice == "1":
        add(firstNumber, secondNumber)
    elif choice == "2":
        subtract(firstNumber, secondNumber)
    elif choice == "3":
        multiply(firstNumber, secondNumber)
    elif choice == "4":
        divide(firstNumber, secondNumber)
    else:
        print("Invalid Choice")
        break