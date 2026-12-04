import mymath

# Now you can use the functions from mymath.py
choice = input("Enter 1 for Factorial, 2 for Prime Check, 3 for Reverse: ")

if choice == '1':
    num = int(input("Enter number: "))
    print(f"Factorial: {mymath.factorial(num)}")
elif choice == '2':
    num = int(input("Enter number: "))
    print(f"Is Prime? {mymath.is_prime(num)}")
elif choice == '3':
    num = int(input("Enter number: "))
    print(f"Reversed: {mymath.reverse_number(num)}")