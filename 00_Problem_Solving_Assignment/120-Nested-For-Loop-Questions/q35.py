s = input("Enter a word: ")
for i in range(len(s)):
    char1 = s[i]
    for j in range(len(s)):
        char2 = s[j]
        diff =  ord(char2)-ord(char1)
        if diff>0:
            print(f"({char1} {char2} -> Increasing)", end=" ")
        elif diff<0:
            print(f"({char1} {char2} -> Decreasing)", end=" ")
        elif diff == 0:
            print(f"({char1} {char2} -> Same)", end=" ")