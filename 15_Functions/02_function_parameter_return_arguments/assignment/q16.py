def format_name(first, last, uppercase=False):
    full_name = f"{first} {last}"
    return full_name.upper() if uppercase else full_name


print(format_name("John", "Doe"))                
print(format_name("John", "Doe", uppercase=True))