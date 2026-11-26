n = int(input("Enter the number of matrix you want: "))
for i in range(1,n+1):
    for j in range(1,n+1):
        if i == j:
            print(1, end=" ")
        elif i != j:
            print(0, end=" ")
    print()    
    