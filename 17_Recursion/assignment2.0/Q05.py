5

def commun(a, b):
    if b == 0:
        return a

    return commun(b, a % b)


print(commun(18, 48)) 