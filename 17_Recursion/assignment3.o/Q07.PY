# 7  check wether a number or a digit
def contains_digits(number,target):
    if number %10 == target:
        return True
    if number<10:
        return False
    return contains_digits(number//10,target)
print(contains_digits(4826,8))
