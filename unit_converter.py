def length_converter():
    print("\n1. Meters to Kilometers")
    print("2. Kilometers to Meters")
    choice = input("Enter choice: ")

    try:
        value = float(input("Enter value: "))
        if choice == "1":
            print("Result:", value / 1000, "km")
        elif choice == "2":
            print("Result:", value * 1000, "m")
        else:
            print("Invalid choice")
    except ValueError:
        print("Please enter a valid number")


def weight_converter():
    print("\n1. Kilograms to Grams")
    print("2. Grams to Kilograms")
    choice = input("Enter choice: ")

    try:
        value = float(input("Enter value: "))
        if choice == "1":
            print("Result:", value * 1000, "g")
        elif choice == "2":
            print("Result:", value / 1000, "kg")
        else:
            print("Invalid choice")
    except ValueError:
        print("Please enter a valid number")


def temperature_converter():
    print("\n1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    choice = input("Enter choice: ")

    try:
        value = float(input("Enter temperature: "))
        if choice == "1":
            print("Result:", (value * 9/5) + 32, "F")
        elif choice == "2":
            print("Result:", (value - 32) * 5/9, "C")
        else:
            print("Invalid choice")
    except ValueError:
        print("Please enter a valid number")


def main():
    while True:
        print("\n===== UNIT CONVERTER =====")
        print("1. Length")
        print("2. Weight")
        print("3. Temperature")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            length_converter()
        elif choice == "2":
            weight_converter()
        elif choice == "3":
            temperature_converter()
        elif choice == "4":
            print("Thank you!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
