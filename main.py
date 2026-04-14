# ================================================
#   ASSIGNMENT: Factorials and Fibonacci in Python
# ================================================


# ─────────────────────────────────────────────
# PART 1: FACTORIAL
# ─────────────────────────────────────────────
# The factorial of a number is the product of all
# positive integers from 1 up to that number.
# Example: 5! = 5 x 4 x 3 x 2 x 1 = 120

# METHOD 1: Using a Loop
def factorial_loop(n):
    result = 1
    for i in range(1, n + 1):
        result = result * i
    return result

# METHOD 2: Using Recursion (function calls itself)
def factorial_recursion(n):
    if n == 0 or n == 1:   # base case - stop here
        return 1
    else:
        return n * factorial_recursion(n - 1)  # calls itself


# ─────────────────────────────────────────────
# PART 2: FIBONACCI
# ─────────────────────────────────────────────
# Fibonacci is a sequence where each number is the
# SUM of the two numbers before it.
# Example: 0, 1, 1, 2, 3, 5, 8, 13, 21 ...

# METHOD 1: Using a Loop
def fibonacci_loop(n):
    sequence = []       # empty list to store numbers
    a, b = 0, 1         # first two numbers
    for i in range(n):
        sequence.append(a)   # add current number to list
        a, b = b, a + b      # move forward in the sequence
    return sequence

# METHOD 2: Using Recursion
def fibonacci_recursion(n):
    if n == 0:          # base case 1
        return 0
    elif n == 1:        # base case 2
        return 1
    else:
        return fibonacci_recursion(n - 1) + fibonacci_recursion(n - 2)


# ─────────────────────────────────────────────
# MAIN PROGRAM - Run and display results
# ─────────────────────────────────────────────

print("=" * 45)
print("         FACTORIAL RESULTS")
print("=" * 45)

number = 6
print(f"Factorial of {number} (using loop)      : {factorial_loop(number)}")
print(f"Factorial of {number} (using recursion) : {factorial_recursion(number)}")

print()
print("=" * 45)
print("         FIBONACCI RESULTS")
print("=" * 45)

terms = 10
print(f"First {terms} Fibonacci numbers (loop)      : {fibonacci_loop(terms)}")
print(f"First {terms} Fibonacci numbers (recursion) : ", end="")
print([fibonacci_recursion(i) for i in range(terms)])