import math

def calculator():
    while True:
        print("\n===== Calculator =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Scientific Operations")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "6":
            print("Calculator Closed.")
            break

        if choice in ["1", "2", "3", "4"]:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == "1":
                print("Result:", num1 + num2)

            elif choice == "2":
                print("Result:", num1 - num2)

            elif choice == "3":
                print("Result:", num1 * num2)

            elif choice == "4":
                if num2 != 0:
                    print("Result:", num1 / num2)
                else:
                    print("Cannot divide by zero!")

        elif choice == "5":
            print("\nScientific Operations")
            print("1. Square Root")
            print("2. Power")
            print("3. Sin")
            print("4. Cos")

            sci_choice = input("Enter choice: ")

            if sci_choice == "1":
                num = float(input("Enter number: "))
                print("Result:", math.sqrt(num))

            elif sci_choice == "2":
                base = float(input("Enter base: "))
                exp = float(input("Enter exponent: "))
                print("Result:", math.pow(base, exp))

            elif sci_choice == "3":
                angle = float(input("Enter angle in degrees: "))
                print("Result:", math.sin(math.radians(angle)))

            elif sci_choice == "4":
                angle = float(input("Enter angle in degrees: "))
                print("Result:", math.cos(math.radians(angle)))

            else:
                print("Invalid scientific choice!")

        else:
            print("Invalid choice!")

calculator()