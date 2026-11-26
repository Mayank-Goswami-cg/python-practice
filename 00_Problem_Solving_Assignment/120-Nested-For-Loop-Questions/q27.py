s = input("Enter any word: ")
v = "aeiouAEIOU"
for char in s:
    if char in v:
        print(char, "= Vowel")
    else:
        print(char, "= Consonant")