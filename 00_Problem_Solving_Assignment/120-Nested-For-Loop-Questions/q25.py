s1 = input("Enter first string: ").upper()
s2 = input("Enter second string: ").upper()
count = 0 
for chr in s1:
    for chr1 in s2:
        if chr == chr1:
            count+=1
print("Count of matching characters is: ",count)
