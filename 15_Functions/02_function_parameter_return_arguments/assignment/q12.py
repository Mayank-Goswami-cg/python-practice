def count_digits(number):
    if number == 0:
        return 1
    count = 0
    num = abs(number)
    while num > 0:
        count += 1
        num //= 10
    return count


print(count_digits(12345))  
print(count_digits(0))      