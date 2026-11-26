# Find the base case!

def total(n):
    if n == 0:
        return 0

    return n + total(n - 1)

# when the value of n becomes 0 the execution enters the if statement and in that if statement we have return 0 which terminates the further. which results in no further recursion.

