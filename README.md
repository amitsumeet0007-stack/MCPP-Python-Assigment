MCPP Python Assignment

Student Details

- Name: Sumeet A H
- USN: MT26CI106
- Section: F
- Subject: Modern Computing and Python Programming

Assignment Programs

1. Simple Calculator ("calculator.py")
2. Nested Loop Program ("patterns.py")
3. Python Module Program ("mymath.py" and "main.py")



Q1. Simple Calculator ("calculator.py")

Aim

To write a Python program that performs addition, subtraction, multiplication, and division using separate functions and a menu-driven system.

Explanation

This program is a simple calculator. It displays a menu containing five options: Addition, Subtraction, Multiplication, Division, and Exit.

The user selects an operation by entering a number. The program takes two numbers from the user and performs the selected operation.

Separate functions are created for each operation:

- "add()" – performs addition.
- "subtract()" – performs subtraction.
- "multiply()" – performs multiplication.
- "divide()" – performs division.

The "while" loop repeats the menu until the user selects Exit. The program also handles division by zero by displaying a suitable message.

Concepts Used

- Functions
- User input
- "if", "elif", and "else"
- "while" loop
- Arithmetic operators
- Error handling for division by zero

Conclusion

Thus, the simple calculator program was created and executed successfully using Python functions and a menu-driven system.



Q2. Nested-Loop Program ("patterns.py")

Aim

To write a Python program using a nested loop to display multiplication tables from 1 to 10 in a neat grid.

Explanation

A nested loop means a loop inside another loop.

In this program, the outer loop runs from 1 to 10. The inner loop also runs from 1 to 10. Both loops are used to calculate and print the multiplication tables.

The multiplication operator "*" is used to multiply the values of the outer and inner loops.

The "print()" statement with "end=" "" prints the values on the same line. Another "print()" statement moves the output to the next line after each row.

Concepts Used

- Nested loops
- "for" loop
- "range()"
- Multiplication operator
- "print()" statement
- "end=" "" for printing on the same line

Conclusion

Thus, the nested-loop program was created and executed successfully to display multiplication tables from 1 to 10 in a grid format.



Q3. Program as a Module ("mymath.py" and "main.py")

Aim

To create a Python module containing functions and use those functions in another Python program using the "import" statement.

Explanation

In this program, two Python files are used: "mymath.py" and "main.py".

1. mymath.py

The "mymath.py" file contains three functions:

- "factorial(n)" – calculates the factorial of a number.
- "is_prime(n)" – checks whether a number is prime.
- "reverse_number(n)" – reverses a number.

These functions are written in one file so that they can be reused in another program.

2. main.py

The "main.py" file imports the module using:

"import mymath"

The program displays a menu asking the user to choose an operation. Based on the user's choice, it calls the required function from "mymath.py".

For example:

- Choice 1 calculates factorial.
- Choice 2 checks whether the number is prime.
- Choice 3 reverses the number.
- Choice 4 exits the program.

Concepts Used

- Python modules
- Functions
- "import" statement
- User input
- Conditional statements
- Code reusability

Conclusion

Thus, the Python module program was created and executed successfully using two files, "mymath.py" and "main.py". It demonstrates how functions written in one file can be reused in another file using the import statement.

---

Overall Conclusion

All three Python assignment programs were completed successfully. The assignment demonstrates the use of functions, arithmetic operations, loops, nested loops, conditional statements, modules, and code reusability in Python.

Repository Files

- "calculator.py" – Simple Calculator
- "patterns.py" – Multiplication Tables Using Nested Loops
- "mymath.py" – Module Functions
- "main.py" – Main Program for Module
- "README.md" – Assignment details and explanations
