s1 = input("Enter the first string: ")
s2 = input("Enter the second string: ")
checked_chars=""
common_chars=""
for char1 in s1:
    if char1 not in checked_chars:
        found = False
        for char2 in s2:
            if char1 == char2:
                found = True
        if found:
            common_chars += char1 + " "
    checked_chars += char1
print(f"Common Characters includes: {common_chars}")