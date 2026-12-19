# Name: Abhay Yadav
# Roll Number: RU-25-10038
# Unit: 1
# Question: 1.1
# Program: Menu-Driven Number Theory & Pattern Suite

import math

while True:
    print("\n========== NUMBER THEORY MENU ==========")
    print("1. Prime Check and Prime Factors")
    print("2. Armstrong and Palindrome Check")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input! Enter a number.")
        continue

    if choice == 1:
        try:
            num = int(input("Enter a positive number: "))
            if num <= 0:
                print("Please enter a positive number.")
                continue

            # Prime Check
            if num > 1:
                is_prime = True
                for i in range(2, int(math.sqrt(num)) + 1):
                    if num % i == 0:
                        is_prime = False
                        break

                if is_prime:
                    print(num, "is a Prime Number")
                else:
                    print(num, "is not a Prime Number")
            else:
                print(num, "is not a Prime Number")

            # Prime Factors
            n = num
            factors = []
            divisor = 2

            while n > 1:
                if n % divisor == 0:
                    factors.append(divisor)
                    n //= divisor
                else:
                    divisor += 1

            print("Prime Factors:", factors)

        except ValueError:
            print("Please enter a valid integer.")

    elif choice == 2:
        try:
            num = int(input("Enter a number: "))

            # Armstrong Check
            digits = str(abs(num))
            power = len(digits)
            total = sum(int(digit) ** power for digit in digits)

            if num >= 0 and total == num:
                print(num, "is an Armstrong Number")
            else:
                print(num, "is not an Armstrong Number")

            # Palindrome Check
            reverse = str(num)[::-1]

            if str(num) == reverse:
                print(num, "is a Palindrome Number")
            else:
                print(num, "is not a Palindrome Number")

        except ValueError:
            print("Please enter a valid integer.")

    elif choice == 3:
        try:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))

            gcd = math.gcd(a, b)

            if a == 0 and b == 0:
                print("GCD and LCM are undefined for both zero.")
            else:
                lcm = abs(a * b) // gcd if gcd != 0 else 0
                print("GCD =", gcd)
                print("LCM =", lcm)

        except ValueError:
            print("Please enter valid integers.")

    elif choice == 4:
        try:
            rows = int(input("Enter number of rows: "))

            if rows <= 0:
                print("Rows must be positive.")
                continue

            for i in range(1, rows + 1):
                for j in range(1, i + 1):
                    print(j, end=" ")
                print()

        except ValueError:
            print("Please enter a valid number.")

    elif choice == 5:
        pass

    elif choice == 6:
        print("Program terminated successfully.")
        break

    else:
        print("Invalid choice! Please try again.")
        continue