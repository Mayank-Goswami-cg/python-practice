# 2 print even numbers from 2 to N
def even_numb(n):
    if n<2:
        return
    even_numb(n-1)
    if n%2 ==0:
        print(n)
(even_numb(10))

