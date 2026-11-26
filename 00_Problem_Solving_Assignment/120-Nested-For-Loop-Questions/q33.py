s = input("Enter any string: ")
for i in range(len(s)):
    for j in range(len(s)):
        if s[i].isupper() and s[j].isupper():
            print(f"{s[i]}-{s[j]} (upper)",end=" ")
        elif s[i].islower() and s[j].islower():
            print(f'{s[i]}-{s[j]} (lower)',end=" ")