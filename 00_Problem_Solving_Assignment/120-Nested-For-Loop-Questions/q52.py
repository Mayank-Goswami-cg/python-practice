n = int(input("Enter any number: "))

for i in range(2,n+1):
    for j in range(2,i):
        if i%j == 0:
            break
    else :
        print(f"{i}=>1, {i}",end= " ")