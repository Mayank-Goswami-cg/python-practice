s = input("Enter any word: ").upper()
l = len(s)
for i in range(0,l):
    for j in range(3):
        print(s[i],end="")
    print()