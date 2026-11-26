n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))
for i in range(1,n1+1):
    if n1%i == 0:
        for j in range(1,n2+1):
            if n2%j == 0 and i==j:
                print(j,end=" ")