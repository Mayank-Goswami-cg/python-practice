row = int(input("Enter the number of rows: "))
column = int(input("Enter the number of column: "))

for i in range(0,row):
    for j in range(0,column):
        print(f"({i},{j})", end= " ")
    print()