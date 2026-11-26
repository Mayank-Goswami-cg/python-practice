n = int(input("Enter the number of matrix you want: "))
for i in range(1,n+1):
    for j in range(1,n+1,2):
        print(j, end=" ")
    print()