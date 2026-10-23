def calculate(a, b):
    return a+b, a-b, a*b, a//b
sum, diff, mult, quotient = calculate(10, 5)
print("Sum: ",sum)
print("Difference: ",diff)
print("Multiplication: ",mult)
print("Qoutient: ",quotient)