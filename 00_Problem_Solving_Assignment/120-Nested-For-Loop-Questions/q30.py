s = input("Enter any string: ")
for char1 in range(len(s)):
    for char2 in range(len(s)):
        if s[char1] != s[char2]:

            print(s[char1], s[char2])
