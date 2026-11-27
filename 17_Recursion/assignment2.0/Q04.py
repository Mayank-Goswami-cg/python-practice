4

def count(text,ch):
    if len(text) == 0:
        return 0
    if text[0] == ch:
        return 1+ count(text[1:],ch)
    else :
        return count(text[1:],ch)
print(count("programming","m"))

