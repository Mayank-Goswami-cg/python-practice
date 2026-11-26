s = input("Enter a sentance: ").split()
for i in range(len(s)):
    char1 = s[i]
    for j in range(len(s)):
        char2 = s[j]
        if (char1!=char2) and len(char1)==len(char2):
            print(char1, char2)