count = 1
def count_up(n):
    global count
    if n < count:
        return
    print(count)
    count+=1
    count_up(n)

count_up(4)