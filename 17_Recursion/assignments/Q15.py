# 15. Trace the return values (5 marks)
# Without running the code, write the value returned by mystery(4) and show the return calculation.

def mystery(n):
    if n <= 1:
        return n

    return mystery(n - 1) + mystery(n - 2)

print(mystery(4))