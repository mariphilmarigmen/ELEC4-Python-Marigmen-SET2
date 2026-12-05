# Name: MARIGMEN, MARIPHIL A.
# Section: IV-BSIT-C
# Activity: P6

# Base Case: n == 0 or n == 1
# Recursive Call: n * factorial(n - 1)
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# Base Case: n <= 1
# Recursive Call: fibonacci(n - 1) + fibonacci(n - 2)
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base Case: n == 1
# Recursive Call: n + sum_numbers(n - 1)
def sum_numbers(n):
    if n == 1:
        return 1
    return n + sum_numbers(n - 1)


# Base Case: Empty list
# Recursive Call: search(items[1:], target)
def search(items, target):

    if len(items) == 0:
        return False

    if items[0] == target:
        return True

    return search(items[1:], target)


while True:

    print("\n===== RECURSION TOOLKIT =====")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum Numbers")
    print("4. Search Item")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        n = int(input("Enter a number: "))

        print("Factorial:", factorial(n))

    elif choice == "2":

        n = int(input("Enter number of terms: "))

        print("Fibonacci Sequence:")

        for i in range(n):
            print(fibonacci(i), end=" ")

        print()

        print(f"\nNth Fibonacci Number: {fibonacci(n - 1)}")

    elif choice == "3":

        n = int(input("Enter a number: "))

        print("Sum:", sum_numbers(n))

    elif choice == "4":

        items = input(
            "Enter items separated by commas: "
        ).split(",")

        target = input("Enter item to search: ")

        print("Found:", search(items, target))

    elif choice == "5":

        print("Program terminated.")
        break

    else:

        print("Invalid choice.")