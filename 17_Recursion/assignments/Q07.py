sum = 0
count=1
def sum_to(n):
    global count
    global sum
    if count > n:
        return sum
    sum += count
    count += 1
    return sum_to(n)

print(sum_to(5))