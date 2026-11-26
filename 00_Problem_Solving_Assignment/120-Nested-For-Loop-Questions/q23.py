s = input("Enter any word: ").upper()
is_checked=" "
for chr in s:

    
    for chr1 in s:
        if chr not in is_checked:
            if chr == chr1:
                print(f"{chr}/{chr1} is Same")
                is_checked += chr
