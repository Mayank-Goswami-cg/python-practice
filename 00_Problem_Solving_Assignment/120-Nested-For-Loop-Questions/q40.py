s = input("Enter more than two words: ").split()
for i in range(len(s)):
    char1 = s[i]
    for j in range(len(s)):
        char2 = s[j]
        for l in range(len(char1)):
            for L in range(len(char2)):
                if (char1 != char2) and char1[l] == char2[L]:
                    print(char1,char2)
