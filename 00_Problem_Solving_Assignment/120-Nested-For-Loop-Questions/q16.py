n = int(input("Enter the number of matrix you want: "))
for i in range(1,n+1):
    for j in range(1,n+1):
        if i%j == 0:
            print("X", end=" ")
        elif i%j != 0:
            print("-", end=" ")
    print()    
    