# Full Name: Cyven John J. Pastrana
# Section: IV-BSIT A
# Activity: P6 - Recursion Toolkit
# Date: November 24, 2026

# Base case: If n is 0, return 1.
# Recursive call: Multiply n by factorial(n - 1).
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


# Base cases: The first term is 0 and the second term is 1.
# Recursive call: Add fibonacci(n - 1) and fibonacci(n - 2).
def fibonacci(n):
    if n == 1:
        return 0
    if n == 2:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: If n is 0, return 0.
# Recursive call: Add n to sum_numbers(n - 1).
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base cases: Return False if empty, or True if the first item matches.
# Recursive call: Search the remaining items using items[1:].
def search(items, target):
    if len(items) == 0:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


# Ask again until the user enters a whole number in the allowed range.
def get_number(minimum, maximum):
    while True:
        try:
            number = int(input("Enter n: "))

            if minimum <= number <= maximum:
                return number

            print(f"Enter a number from {minimum} to {maximum}.")

        except ValueError:
            print("Invalid input. Enter a whole number.")


def main():

    while True:
        print("\nRECURSION TOOLKIT")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of numbers")
        print("4. Search a list")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            print("Enter a number from 0 to 100.")
            n = get_number(0, 100)
            print(f"{n}! = {factorial(n)}")

        elif choice == "2":
            print("Enter a number from 1 to 25.")
            n = get_number(1, 25)

            print(f"Fibonacci term {n}: {fibonacci(n)}")
            print(f"First {n} terms:")

            # This loop is outside the recursive function.
            for number in range(1, n + 1):
                print(fibonacci(number), end=" ")

            print()

        elif choice == "3":
            print("Enter a number from 0 to 100.")
            n = get_number(0, 100)
            print(f"Sum from 1 to {n}: {sum_numbers(n)}")

        elif choice == "4":
            items = input("Enter items separated by spaces: ").split()

            if len(items) > 100:
                print("Please enter no more than 100 items.")
                continue

            target = input("Enter the item to search: ").strip()

            print("List:", items)
            print("Found:", search(items, target))

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Enter 1 to 5.")


if __name__ == "__main__":
    main()
