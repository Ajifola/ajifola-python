# Ajifola Python — Python Programming & Practical Development

A hands-on Python learning repository documenting the development of core programming skills through structured exercises and practical command-line applications.

**Maintainer:** Ajifola  
**Repository:** [Ajifola Python](https://github.com/Ajifola/ajifola-python)

---

## Project Overview

This repository documents my structured journey in Python programming, progressing from foundational concepts to programming logic and practical application development.

The goal is to develop strong programming fundamentals, write clean and reusable code, handle user input safely, and build practical applications that solve simple problems.

Each phase includes focused exercises and practical implementation.

## Learning Roadmap

### Phase 1 — Python Foundations

**Status:** Completed

Core concepts covered:

- Introduction to Python and its ecosystem
- Python syntax, indentation and comments
- Variables and naming conventions
- Built-in data types
- User input and type conversion
- Arithmetic, comparison and logical operators
- Conditional statements
- Basic loops
- Introduction to functions
- Git and GitHub workflow practice

**Practical application:** Personal Information Application

### Phase 2 — Programming Logic

**Status:** Completed

Core concepts covered:

- Conditional statements: `if`, `elif` and `else`
- `for` and `while` loops
- Loop control: `break` and `continue`
- Defining and calling functions
- Parameters and arguments
- Default parameters
- Local and global variable scope
- Return values
- Functions calling other functions
- Combining functions, conditions and loops
- Input validation and exception handling

**Practical application:** Shopping Discount Calculator

---

## Project Structure

```text
ajifola-python/
│
├── phase2/
│   ├── conditions.py
│   ├── loops.py
│   └── functions.py
│
├── hello.py
├── variables.py
├── data_types.py
├── operators.py
├── user_input.py
├── personal_info.py
├── conditions.py
├── grades.py
├── age_checker.py
├── loops.py
├── functions.py
├── personal_info_app.py
├── shopping_discount_calculator.py
│
├── .gitignore
└── README.md
```

*The structure lists the main learning and practical files. Additional practice files may also be present.*

---

## Featured Practical Project

### Shopping Discount Calculator

A command-line application that calculates a 10% discount on purchases and tracks the user's total savings across multiple purchases.

**Key features**

- Accepts purchase prices from the user.
- Calculates a 10% discount.
- Displays the original price, discount and final price.
- Rejects zero and negative prices.
- Handles invalid text input using `try/except`.
- Allows multiple purchases in one session.
- Validates the user's yes/no response.
- Tracks accumulated savings.
- Displays a final shopping summary.

**Run the application**

```powershell
python shopping_discount_calculator.py
```

**Example calculation**

| Description | Amount |
|---|---:|
| Original price | 50,000 |
| Discount (10%) | 5,000 |
| Final price | 45,000 |

---

## Requirements

- Python 3.12 or later
- Visual Studio Code or another code editor
- A terminal (PowerShell examples are provided)
- Git for version control

The exercises use Python's standard library and do not require external packages.

## Getting Started

### 1. Clone the repository

```powershell
git clone https://github.com/Ajifola/ajifola-python.git
```

### 2. Enter the project directory

```powershell
cd ajifola-python
```

### 3. Create a virtual environment

```powershell
py -m venv venv
```

### 4. Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Run the exercises

For example:

```powershell
python phase2/functions.py
python phase2/loops.py
python phase2/conditions.py
```

Run the practical application:

```powershell
python shopping_discount_calculator.py
```

---

## Development Practices

This repository emphasises:

- Clear variable and function naming.
- Consistent indentation and readable code.
- Reusable functions instead of unnecessary repetition.
- Input validation and basic error handling.
- Practical testing through execution.
- Version control using Git and GitHub.
- Progressive improvement through structured learning.

## Learning Objectives

By completing these phases, I have developed practical experience in:

1. Writing and executing Python programs.
2. Working with variables, data types and operators.
3. Controlling program flow with conditions and loops.
4. Creating reusable functions.
5. Managing function parameters, scope and return values.
6. Handling invalid user input.
7. Combining multiple programming concepts into working applications.

## Future Development

This repository will continue to grow through subsequent Python learning phases and practical projects.

The long-term objective is to apply Python programming to automation, system administration, DevOps engineering and cybersecurity.

---

**Project:** Ajifola Python Learning Journey  
**GitHub:** [github.com/Ajifola/ajifola-python](https://github.com/Ajifola/ajifola-python)