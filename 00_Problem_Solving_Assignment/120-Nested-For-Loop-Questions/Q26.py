# 1. Ask the user to enter a string
text = input("Enter a string: ")

# 2. Keep track of characters we have already counted so we don't repeat them
checked_chars = ""

# 3. Go through each character one by one
for char in text:
  
  # 4. Check if we have already counted this character
  if char not in checked_chars:
    
    # Count how many times this character appears using a loop
    count = 0
    for c in text:
      if c == char:
        count += 1
        
    # Print the result
    print(f"{char} = {count}")
    
    # Mark this character as checked so we skip it next time
    checked_chars += char