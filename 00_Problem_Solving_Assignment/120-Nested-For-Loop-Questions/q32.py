s = input("Enter any string: ")
vowel = "aeiouAEIOU"
for i in range(len(s)):
    for j in range(len(s)):
        if s[i] in vowel and s[j] not in vowel:
            print(f"{s[i]}-{s[j]},", end=" ")