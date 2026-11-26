def answer(n):
    if n == 0:
        return 0

    return n + answer(n - 1) # We have to use return in this line

print(answer(3))