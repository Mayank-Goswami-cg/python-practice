s = input("Enter more than two words: ").split()
for i in range(len(s)):
    char1=s[i]
    for j in range(len(s)):
        char2=s[j]
        if (char1 != char2) and char1[len(char1)-1] == char2[len(char2)-1]:
            print(char1, char2)