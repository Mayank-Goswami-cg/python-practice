s = input("Enter a word: ")
for i in range(len(s)):
    char1 = s[i]
    for j in range(len(s)):
        char2 = s[j]
        diff =  abs(ord(char1)-ord(char2))
        print(f"({char1} {char2} -> {diff})", end=" & ")