#1 print a message N times
def msg_Print(n):
    if n==3:
        return "hello"
    print("hello")
    return msg_Print(n+1)
print(msg_Print(1))

