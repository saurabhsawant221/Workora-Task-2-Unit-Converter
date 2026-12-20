
import math


# ---------- LENGTH CONVERSIONS ----------

def km_to_miles(km):
    return km / 1.609344


def miles_to_km(miles):
    return miles * 1.609344


# ---------- WEIGHT CONVERSIONS ----------

def kg_to_pounds(kg):
    return kg * 2.2046226218


def pounds_to_kg(pounds):
    return pounds / 2.2046226218


# ---------- TEMPERATURE CONVERSIONS ----------

def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9


# ---------- INPUT VALIDATION ----------

def get_number(prompt, allow_negative=False):
    while True:
        user_input = input(prompt).strip()

        try:
            number = float(user_input)

            if not math.isfinite(number):
                print("Please enter a valid finite number.")
                continue

            if not allow_negative and number < 0:
                print("Negative values are not allowed. Try again.")
                continue

            return number

        except ValueError:
            print("That is not a number. Try again.")


# ---------- MAIN PROGRAM ----------

def main():

    while True:

        print("\n=== UNIT CONVERTER ===")
        print("1. Kilometres to Miles")
        print("2. Miles to Kilometres")
        print("3. Kilograms to Pounds")
        print("4. Pounds to Kilograms")
        print("5. Celsius to Fahrenheit")
        print("6. Fahrenheit to Celsius")
        print("0. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "0":
            print("Thank you for using Unit Converter!")
            break

        elif choice == "1":
            value = get_number("Enter distance in kilometres: ")
            result = km_to_miles(value)
            print(f"{value:.2f} km = {result:.2f} miles")

        elif choice == "2":
            value = get_number("Enter distance in miles: ")
            result = miles_to_km(value)
            print(f"{value:.2f} miles = {result:.2f} km")

        elif choice == "3":
            value = get_number("Enter weight in kilograms: ")
            result = kg_to_pounds(value)
            print(f"{value:.2f} kg = {result:.2f} pounds")

        elif choice == "4":
            value = get_number("Enter weight in pounds: ")
            result = pounds_to_kg(value)
            print(f"{value:.2f} pounds = {result:.2f} kg")

        elif choice == "5":
            value = get_number(
                "Enter temperature in Celsius: ",
                allow_negative=True
            )
            result = celsius_to_fahrenheit(value)
            print(f"{value:.2f} °C = {result:.2f} °F")

        elif choice == "6":
            value = get_number(
                "Enter temperature in Fahrenheit: ",
                allow_negative=True
            )
            result = fahrenheit_to_celsius(value)
            print(f"{value:.2f} °F = {result:.2f} °C")

        else:
            print("Invalid menu option. Please choose 0 to 6.")


# Run the program

if __name__ == "__main__":
    main()
