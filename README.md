MCPP – Python Programming Assignment

Student Information

- Name: Sumeet A H
- USN: MT26CI106
- Section: F
- Subject: Modern Computing and Python Programming

---

Introduction

Python is a popular high-level programming language known for its simple syntax and easy readability.

This assignment consists of three practical Python programs developed to understand the fundamental concepts of programming.

The programs demonstrate the use of functions, loops, conditional statements, arithmetic operators, and user-defined modules.

List of Programs

1. Simple Calculator – "calculator.py"
2. Multiplication Tables Using Nested Loops – "patterns.py"
3. Mathematical Operations Using Python Modules – "mymath.py" and "main.py"

---

Q1. Simple Calculator ("calculator.py")

Aim

To develop a menu-driven calculator using Python functions to perform addition, subtraction, multiplication, and division.

Program Description

This program works like a basic mathematical calculator. It allows users to select an arithmetic operation from a displayed menu.

The program accepts two numbers from the user and calculates the result according to the selected operation.

Four separate functions are created to perform the calculations:

1. "add()" – Adds two numbers and returns their sum.
2. "subtract()" – Subtracts the second number from the first number.
3. "multiply()" – Multiplies two given numbers.
4. "divide()" – Divides the first number by the second number.

A "while" loop is used to keep the calculator running until the user chooses the Exit option.

Conditional statements are used to identify the user's selection. The program also checks division by zero to avoid an invalid calculation.

Algorithm / Working Steps

1. Start the program.
2. Display the available arithmetic operations.
3. Ask the user to enter their choice.
4. Read two numbers from the user.
5. Call the corresponding mathematical function.
6. Calculate the selected operation.
7. Display the result.
8. Repeat the menu until Exit is selected.
9. Stop the program.

Concepts Applied

- User-defined functions
- Arithmetic operators
- While loop
- Conditional statements
- User input and output
- Basic error handling

Learning Outcome

Through this program, I learned how to divide a program into smaller functions and use conditional statements to perform different operations. I also understood how a loop can make a menu-driven application run repeatedly.

Conclusion

The Simple Calculator was implemented successfully using Python. It performs four basic arithmetic operations and provides a simple way to understand functions, loops, and decision-making statements.

---

Q2. Multiplication Tables Using Nested Loops ("patterns.py")

Aim

To write a Python program using nested loops to generate multiplication tables from 1 to 10 in a systematic grid format.

Program Description

A nested loop is a programming structure in which one loop is placed inside another loop.

In this program, two "for" loops are used to generate multiplication tables.

The outer loop selects the number whose table is to be displayed. The inner loop performs multiplication from 1 to 10.

For every iteration, the program multiplies the current outer loop value by the inner loop value and displays the result.

The "print()" statement with "end=" "" helps display the values in the same row. Once an inner loop finishes, the next row is printed.

Algorithm / Working Steps

1. Start the program.
2. Initialize the outer loop from 1 to 10.
3. Select the current multiplication table.
4. Start the inner loop from 1 to 10.
5. Multiply the outer loop value by the inner loop value.
6. Display the multiplication result.
7. Repeat the inner loop until all values are printed.
8. Move to the next row.
9. Continue until all ten tables are completed.
10. Stop the program.

Sample Output

1   2   3   4   5   6   7   8   9   10
2   4   6   8   10  12  14  16  18  20
3   6   9   12  15  18  21  24  27  30
4   8   12  16  20  24  28  32  36  40
...
10  20  30  40  50  60  70  80  90  100

Concepts Applied

- Nested "for" loops
- Outer and inner loops
- "range()" function
- Multiplication operator
- Print statement
- Output formatting

Learning Outcome

This program helped me understand how nested loops work and how repeated calculations can be performed automatically. I learned how to control two loops together to generate structured output.

Conclusion

The multiplication table program was successfully developed using nested loops. It demonstrates how loops can reduce repeated code and perform multiple calculations efficiently.

---

Q3. Mathematical Operations Using Python Modules ("mymath.py" and "main.py")

Aim

To create a user-defined Python module containing mathematical functions and access those functions from another Python file using the "import" statement.

Program Description

A Python module is a file that contains reusable Python code, including functions and variables.

In this assignment, the program is divided into two separate files:

1. "mymath.py" – Contains mathematical functions.
2. "main.py" – Imports the module and executes the selected operations.

Part A: mymath.py – Module File

The "mymath.py" file contains three mathematical functions.

1. Factorial Function

The factorial function calculates the product of all positive integers from 1 up to the given number.

Example:

Input: 5
Calculation: 5 × 4 × 3 × 2 × 1
Output: 120

2. Prime Number Function

This function checks whether a given number is prime or not.

A prime number is a number greater than 1 that has exactly two factors: 1 and itself.

Example:

Input: 7
Output: Prime Number

3. Reverse Number Function

This function reverses the digits of a given integer.

Example:

Input: 1234
Output: 4321

These functions are stored in one module so that they can be accessed and reused by another Python program.

Part B: main.py – Main Program

The "main.py" file is responsible for executing the mathematical operations.

First, the module is imported using:

import mymath

After importing the module, the program displays a menu with the following options:

1. Calculate Factorial
2. Check Prime Number
3. Reverse Number
4. Exit

The user selects an option, and the main program calls the corresponding function from the "mymath.py" file.

The result is then displayed on the screen.

Algorithm / Working Steps

1. Create the "mymath.py" file.
2. Define the factorial function.
3. Define the prime-checking function.
4. Define the reverse-number function.
5. Create another file named "main.py".
6. Import the module using "import mymath".
7. Display the mathematical operations menu.
8. Accept the user's choice.
9. Call the selected function from the module.
10. Display the result.
11. Repeat until the user selects Exit.
12. Stop the program.

Concepts Applied

- User-defined modules
- Functions and function calls
- Import statement
- Conditional statements
- Loops
- Return statements
- Code reusability

Learning Outcome

This program helped me understand how Python modules are created and how functions can be shared between different files.

I also learned how the "import" statement connects two Python programs and makes code more organized, reusable, and easier to maintain.

Conclusion

The mathematical module program was successfully implemented using two Python files. It demonstrates the practical use of user-defined modules and explains how functions can be reused in different programs.

---

Technologies and Tools Used

The following tools and technologies were used to develop and manage this assignment:

- Python 3: Used to write and execute Python programs.
- Visual Studio Code: Used as the code editor for developing the programs.
- Git: Used for tracking changes in project files.
- GitHub: Used to upload, store, and manage the assignment repository.

---

How to Run the Programs

Follow these steps to execute the Python programs:

1. Download or clone the assignment repository.
2. Open the project folder in Visual Studio Code.
3. Make sure Python 3 is installed.
4. Open the terminal in the project folder.
5. Run the required Python file using the following commands.

For Simple Calculator

python calculator.py

For Nested Loop Program

python patterns.py

For Module-Based Program

python main.py

Note: Keep "mymath.py" and "main.py" in the same folder because the main program imports the mathematical module.

---

Repository Structure

The repository contains the following files:

MCPP-Python-Assignment/
│
├── calculator.py
│
├── patterns.py
│
├── mymath.py
│
├── main.py
│
└── README.md

File Description

- "calculator.py" – Performs basic arithmetic calculations.
- "patterns.py" – Generates multiplication tables using nested loops.
- "mymath.py" – Stores reusable mathematical functions.
- "main.py" – Imports and executes functions from the mathematical module.
- "README.md" – Provides project information and program explanations.

---

Overall Learning Outcomes

By completing this assignment, I gained practical experience in Python programming and learned how to apply basic programming concepts to solve different problems.

The assignment improved my understanding of:

1. Developing programs using user-defined functions.
2. Performing mathematical operations using Python.
3. Applying nested loops to generate structured output.
4. Creating and importing user-defined modules.
5. Organizing programs into separate files.
6. Using Git and GitHub to manage programming projects.

This practical work also improved my logical thinking, problem-solving ability, and confidence in writing Python programs.

---

Overall Conclusion

All three programs were developed to demonstrate different concepts of Python programming.

The calculator program introduced basic arithmetic operations and functions. The nested loop program demonstrated repeated execution and structured output generation. The module-based program showed how mathematical functions can be organized and reused across multiple Python files.

Through this assignment, I gained practical knowledge of Python programming, code organization, and version control using Git and GitHub.

The assignment helped me build a strong foundation for learning more advanced programming concepts.

---

Author: Sumeet A H

Repository: MCPP Python Assignment

