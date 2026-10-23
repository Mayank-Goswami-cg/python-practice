def counter_fun(count):
    count += 1
    if count==91:
        return count
    return(counter_fun(count))
print(counter_fun(1))


