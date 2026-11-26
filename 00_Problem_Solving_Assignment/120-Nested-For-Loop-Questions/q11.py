row = int(input("Enter the number of rows: "))
column = int(input("Enter the number of columns: "))

for i in range(1,row+1):
    for j in range(2,column+1,2):
        print(j, end=" ")
    print()