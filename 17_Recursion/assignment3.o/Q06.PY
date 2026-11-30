# 6 find the first digit of a number
def first_digit(n):
    if n<10:
        return n
    return first_digit(n//10)
print(first_digit(5837))
