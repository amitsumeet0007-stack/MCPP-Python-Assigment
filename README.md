MCPP – Python Programming Assignment

Student Information

- Name: Sumeet A H
- USN: MT26CI106
- Section: F
- Subject: Modern Computing and Python Programming

---

About This Assignment

This repository contains three Python programming tasks completed as part of the Modern Computing and Python Programming assignment.

The main purpose of this assignment is to develop programming skills and understand how Python concepts are applied to solve basic mathematical and logical problems.

Programs Included

1. Simple Calculator – Performs basic arithmetic calculations.
2. Multiplication Table Generator – Uses nested loops to generate multiplication tables from 1 to 10.
3. Python Module Application – Demonstrates the creation and use of reusable functions through Python modules.

---

Q1. Simple Calculator ("calculator.py")

Objective

To develop a menu-based calculator that performs four basic mathematical operations using Python functions.

Program Description

The calculator accepts two numbers from the user and performs the operation selected from the menu.

Main Features

- Addition of two numbers.
- Subtraction of two numbers.
- Multiplication of two numbers.
- Division of two numbers.
- Repeated calculations using a while loop.
- Handles division by zero with an appropriate message.

Functions Used

- "add()" – Adds two numbers.
- "subtract()" – Finds the difference between two numbers.
- "multiply()" – Multiplies two numbers.
- "divide()" – Divides one number by another.

Programming Concepts

- Function definition and function calling.
- User input and output.
- Arithmetic operators.
- Conditional statements.
- While loop.
- Basic error handling.

Learning Outcome

Through this program, I learned how to divide a problem into smaller functions and develop an interactive calculator using Python. I also understood how loops and conditional statements control program execution.

---

Q2. Multiplication Tables Using Nested Loops ("patterns.py")

Objective

To create a Python program that displays multiplication tables from 1 to 10 using nested loops.

Program Description

This program uses a loop inside another loop to generate multiplication results in a systematic grid format.

The outer loop selects the number, and the inner loop performs multiplication with numbers from 1 to 10.

Main Features

- Generates multiplication tables from 1 to 10.
- Uses two nested for loops.
- Displays results in rows and columns.
- Reduces repetitive coding.
- Produces organized and readable output.

Working Principle

1. The outer loop starts from 1 and ends at 10.
2. It selects the current multiplication table.
3. The inner loop runs from 1 to 10.
4. Both loop values are multiplied.
5. The result is displayed on the screen.
6. After completing one row, the outer loop moves to the next number.
7. The process continues until all tables are generated.

Programming Concepts

- For loop.
- Nested loops.
- "range()" function.
- Multiplication operator.
- Print statement.
- Output formatting using "end".

Learning Outcome

This program helped me understand the relationship between outer and inner loops. I learned how nested loops can solve repetitive problems and generate structured output efficiently.

---

Q3. User-Defined Python Module ("mymath.py" and "main.py")

Objective

To develop a user-defined Python module containing mathematical functions and access those functions from another Python file using the import statement.

Program Description

This program is divided into two Python files:

1. mymath.py

This file contains reusable mathematical functions.

Functions Available

1. Factorial Function

- Calculates the factorial of a given non-negative integer.
- Uses multiplication and repetition to obtain the result.
- Example: 5! = 120.

2. Prime Number Function

- Checks whether a given number is prime or not.
- A prime number has exactly two positive factors: 1 and itself.
- Example: 7 is a prime number.

3. Reverse Number Function

- Reverses the digits of a given integer.
- Example: Input 1234 gives output 4321.

2. main.py

This file acts as the main application.

It imports the "mymath.py" module using:

import mymath

The main program displays a menu with four choices:

- Choice 1 – Calculate factorial.
- Choice 2 – Check prime number.
- Choice 3 – Reverse a number.
- Choice 4 – Exit the program.

The selected function is called from the imported module, and the result is displayed to the user.

Advantages of Using Modules

- Makes programs easier to organize.
- Allows functions to be reused.
- Reduces duplicate code.
- Makes debugging and maintenance easier.
- Separates the main program from supporting functions.

Programming Concepts

- User-defined modules.
- Function creation.
- Import statement.
- Function calling.
- Conditional statements.
- User input.
- Code reusability.

Learning Outcome

By completing this program, I learned how to create a separate Python module, import it into another program, and use its functions. I also understood the importance of modular programming and code organization.

---

Development Tools and Technologies

The following tools and technologies were used to develop and manage the assignment:

- Python 3 – Programming language used to develop the programs.
- Visual Studio Code – Used for writing and editing Python code.
- Git – Used for tracking changes in project files.
- GitHub – Used for storing and managing the assignment repository.

---

How to Run the Programs

Follow these steps to execute the programs:

1. Download or clone the GitHub repository.
2. Open the project folder in Visual Studio Code.
3. Make sure Python 3 is installed.
4. Open the terminal in Visual Studio Code.
5. Select the required Python program.
6. Execute the program using the appropriate command.

Run the Calculator

python calculator.py

Run the Nested Loop Program

python patterns.py

Run the Module-Based Program

python main.py

Important: Keep "mymath.py" and "main.py" in the same folder because the main program imports the module.

---

Repository Structure

The repository contains the following files:

MCPP-Python-Assignment/
│
├── calculator.py
├── patterns.py
├── mymath.py
├── main.py
└── README.md

File Description

- "calculator.py" – Performs basic arithmetic operations.
- "patterns.py" – Generates multiplication tables using nested loops.
- "mymath.py" – Contains reusable mathematical functions.
- "main.py" – Imports and executes the functions from the module.
- "README.md" – Provides project information and program explanations.

---

Overall Learning Outcome

By completing this assignment, I gained practical experience in Python programming and understood how different programming concepts are used to solve problems.

The assignment improved my understanding of functions, arithmetic operations, conditional statements, loops, nested loops, and user-defined modules.

I also gained experience in using Visual Studio Code, Git, and GitHub to develop, organize, and manage programming projects.

These activities helped improve my logical thinking, problem-solving ability, and confidence in writing Python programs.

---

Author: Sumeet A H

Repository: MCPP Python Programming Assignment

Subject: Modern Computing and Python Programming

End of Project
