s = input("Enter a sentance:").split()
for i in range(len(s)-1):
    char1 = s[i]
    for j in range(len(s)-1):
        char2 = s[j]
        diff = abs(len(char1) - len(char2))
        print(f"Difference of length between {char1} & {char2} is {diff}")