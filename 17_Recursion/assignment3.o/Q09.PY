# 9 count vowels in a string
def count_vowels(s, i=0):
    if i == len(s):
        return 0
    return (1 if s[i] in "aeiou" else 0) + count_vowels(s, i + 1)

print(count_vowels("education"))  
