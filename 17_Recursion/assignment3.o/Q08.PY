# 8 calculate lenght of a string
def string_lenght(s,count=0,n=""):
    if n ==s:
        return count
    return string_lenght(s,count+1,n+s[count])
print(string_lenght("coding"))
