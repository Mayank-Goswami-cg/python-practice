for i in range(1,5):
    for j in range(1,5):
        if (i+j)%2 == 0:
            print("E",end=" ")
        elif (i+j)%2 != 0:
            print("O", end=" ")
    print()