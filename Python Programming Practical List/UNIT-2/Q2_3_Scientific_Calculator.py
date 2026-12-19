# Name: Abhay Yadav | Roll No: RU-25-10038
# Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger

import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative real number is requested."""

history = []

def calculate(choice, a, b=None):
    if choice == 1:
        return a + b
    if choice == 2:
        return a - b
    if choice == 3:
        return a * b
    if choice == 4:
        return a / b
    if choice == 5:
        return math.pow(a, b)
    if choice == 6:
        if a < 0:
            raise NegativeSqrtError("Cannot calculate real square root of a negative number.")
        return math.sqrt(a)
    if choice == 7:
        if a <= 0:
            raise ValueError("Logarithm input must be positive.")
        return math.log(a)
    if choice == 8:
        return math.sin(math.radians(a))
    if choice == 9:
        return math.cos(math.radians(a))
    if choice == 10:
        if math.isclose(math.cos(math.radians(a)), 0, abs_tol=1e-12):
            raise ValueError("Tangent is undefined at this angle.")
        return math.tan(math.radians(a))
    raise ValueError("Unknown operation.")

while True:
    print("\n1.Add 2.Subtract 3.Multiply 4.Divide 5.Power 6.Sqrt")
    print("7.Log 8.Sin 9.Cos 10.Tan 11.History 12.Exit")
    try:
        choice = int(input("Choice: "))
        if choice == 12:
            break
        if choice == 11:
            print("\n".join(history) if history else "No valid calculations yet.")
            continue
        if choice not in range(1, 11):
            print("Invalid choice.")
            continue
        a = float(input("Enter number/angle: "))
        b = float(input("Enter second number: ")) if choice in range(1, 6) else None
        result = calculate(choice, a, b)
    except ZeroDivisionError:
        print("Error: division by zero.")
    except NegativeSqrtError as error:
        print("Custom error:", error)
    except ValueError as error:
        print("Value error:", error)
    except OverflowError:
        print("Error: numeric overflow.")
    except Exception as error:
        print("Unexpected error:", error)
    else:
        if math.isfinite(result):
            record = f"Operation {choice}: result = {result}"
            history.append(record)
            print(record)
        else:
            print("Result is not finite; it was not saved.")
    finally:
        print("Audit: calculation attempt completed.")
print("Calculator closed.")
