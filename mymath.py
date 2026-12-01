# mymath.py

# Function to find factorial
def factorial(n):
    if n < 0:
        return "Factorial is not possible for negative numbers"

    result = 1
    for i in range(1, n + 1):
        result = result * i

    return result


# Function to check prime number
def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


# Function to reverse a number
def reverse_number(n):
    rev = 0

    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n = n // 10

    return rev
