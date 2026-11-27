# 5. Count down (4 marks)
# Write countdown(n) that prints every integer from n down to 1, then prints "Done!".

# Constraint: n is a non-negative integer.

def countdown(n):
    if n == 0:
        print("Done!")
        return 
    print(n)
    
    countdown(n-1)
    n -= 1

countdown(3)