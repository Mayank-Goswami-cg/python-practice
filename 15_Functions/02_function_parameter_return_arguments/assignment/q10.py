def get_min_max(a, b):
    if a>b:
        print(f"{a} is the larger one and {b} is the smaller one")
    elif b>a:
        print(f"{b} is the larger one and {a} is the smaller one")
    else :
        print(f"{a} and {b} are equal")

get_min_max(a=int(input("Enter a number: ")), b = int(input("Enter second number: ")))
