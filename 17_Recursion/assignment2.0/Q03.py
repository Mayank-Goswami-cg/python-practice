3

def palndrom(text):
    if len(text) <= 1:
        return True

    if text[0] != text[-1]:
        return False

    return palndrom(text[1:len(text)-1])


print(palndrom("level")) 
print(palndrom("madam"))  

