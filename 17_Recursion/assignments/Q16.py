# 16. Fix the factorial (3 marks)
# This function gives the wrong result for factorial(0). Fix the base case.

def factorial(n):
    if n == 0:
        return 1

    return n * factorial(n - 1)
print(factorial(0))