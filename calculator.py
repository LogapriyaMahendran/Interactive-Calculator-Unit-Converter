# Read number with input validation
def read_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Addition
def addition():
    a = read_number("Enter first number: ")
    b = read_number("Enter second number: ")
    print("Result:", a + b)


# Subtraction
def subtraction():
    a = read_number("Enter first number: ")
    b = read_number("Enter second number: ")
    print("Result:", a - b)


# Multiplication
def multiplication():
    a = read_number("Enter first number: ")
    b = read_number("Enter second number: ")
    print("Result:", a * b)


# Division
def division():
    a = read_number("Enter first number: ")
    b = read_number("Enter second number: ")

    if b == 0:
        print("Error! Cannot divide by zero.")
    else:
        print("Result:", a / b)


# Kilometer to Miles
def km_to_miles(km):
    return km * 0.621371


# Celsius to Fahrenheit
def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


# Kilograms to Pounds
def kg_to_pounds(kg):
    return kg * 2.20462


# Unit Converter
def unit_converter():
    while True:
        print("\n===== UNIT CONVERTER =====")
        print("1. Kilometers to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Kilograms to Pounds")
        print("4. Back to Main Menu")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            km = read_number("Enter kilometers: ")
            result = km_to_miles(km)
            print("Miles:", result)

        elif choice == "2":
            celsius = read_number("Enter Celsius: ")
            result = celsius_to_fahrenheit(celsius)
            print("Fahrenheit:", result)

        elif choice == "3":
            kg = read_number("Enter kilograms: ")
            result = kg_to_pounds(kg)
            print("Pounds:", result)

        elif choice == "4":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid choice! Please enter 1-4.")


# Main Calculator
def main():
    while True:
        print("\n===== INTERACTIVE CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit Converter")
        print("6. Quit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            addition()

        elif choice == "2":
            subtraction()

        elif choice == "3":
            multiplication()

        elif choice == "4":
            division()

        elif choice == "5":
            unit_converter()

        elif choice == "6":
            print("Thank you for using Interactive Calculator!")
            break

        else:
            print("Invalid choice! Please enter 1-6.")


# Program execution
if __name__ == "__main__":
    main()