# Name: Abhay Yadav | Roll No: RU-25-10038
# Unit: 2 | Question: 2.2
# Functional Data Pipeline & Recursive Toolkit

operation_count = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def binary_search(values, target, low, high):
    if low > high:
        return -1
    middle = (low + high) // 2
    if values[middle] == target:
        return middle
    if target < values[middle]:
        return binary_search(values, target, low, middle - 1)
    return binary_search(values, target, middle + 1, high)

def greet(name="Student"):
    global operation_count
    operation_count += 1
    print("Hello,", name)

def show_student(name, course):
    global operation_count
    operation_count += 1
    print(f"Name: {name} | Course: {course}")

def show_scope():
    global operation_count
    local_value = "I am local"
    operation_count += 1
    print(local_value, "| global operation count:", operation_count)

def pipeline(values):
    cleaned = list(filter(lambda x: x >= 0, values))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    squared = list(map(lambda x: x ** 2, evens))
    discounted = list(map(lambda x: round(x * 0.90, 2), squared))
    print("Input:", values)
    print("Cleaned (non-negative):", cleaned)
    print("Even values:", evens)
    print("Squared values:", squared)
    print("After 10% reduction:", discounted)

while True:
    print("\n1.Fibonacci 2.Factorial 3.Recursive sum 4.Binary search")
    print("5.Arguments and scope 6.Data pipeline 7.Exit")
    try:
        choice = int(input("Choice: "))
        if choice == 1:
            n = int(input("Number of terms (0-30): "))
            if not 0 <= n <= 30:
                print("Enter a value from 0 to 30.")
                continue
            print([fibonacci(i) for i in range(n)])
        elif choice == 2:
            n = int(input("Non-negative integer: "))
            if n < 0 or n > 900:
                print("Enter a value from 0 to 900.")
                continue
            print("Factorial:", factorial(n))
        elif choice == 3:
            values = list(map(int, input("Integers separated by spaces: ").split()))
            print("Recursive sum:", recursive_sum(values))
        elif choice == 4:
            values = list(map(int, input("Enter sorted integers: ").split()))
            if values != sorted(values):
                print("List must be sorted.")
                continue
            target = int(input("Target: "))
            print("Index:", binary_search(values, target, 0, len(values) - 1))
        elif choice == 5:
            name = input("Name (blank uses default): ").strip()
            greet(name) if name else greet()
            show_student(course="B.Tech AI & ML", name="Abhay Yadav")
            show_scope()
            print("Operations executed:", operation_count)
        elif choice == 6:
            values = list(map(float, input("Numbers separated by spaces: ").split()))
            pipeline(values)
        elif choice == 7:
            break
        else:
            print("Invalid choice.")
    except ValueError:
        print("Invalid input. Enter valid numbers.")
