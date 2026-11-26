s = input("Enter any string: ")
checked_char1=""
checked_char2=""
for char1 in range(len(s)):
    for char2 in range(len(s)):
        if s[char1] not in checked_char1 and s[char2] not in checked_char2:
            if s[char1] == s[char2]:
                print(f"Equal {s[char1]}/{s[char2]} is Same;", end=" ")
                break
    checked_char1 += s[char1]
    checked_char2 += s[char2]
else:
    print("all unequal pairs are different")
