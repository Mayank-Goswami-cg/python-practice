s1 = input("Enter first string: ").upper()
s2 = input("Enter second string: ").upper()

for chr in s1:
    for chr1 in s2:
        if chr == chr1:
            print(chr,chr1)
