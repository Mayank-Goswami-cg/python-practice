# def calculate(a,b,*args,**kwargs):
#     print(type(args))
#     print(a,b)
#     print(args)
#     print(kwargs)
#     print(type(kwargs))
# print(calculate(1,2,3,4,5,6,7,8,9,p=67,m=57,n=55))       


# def divide(a,*Lavya,b,**Jijaji):
#     print(type(Jijaji))
#     print(type(Lavya))
#     return a, b, Jijaji, Lavya
# print(divide(4,5,8,6,3,78,95,b=55,m=85,n=56,ak=47,rv=96))


# def square(number):
#     """Return the square of a number."""
#     return number * number

# print(square(5))       # 25
# print(square.__doc__)  # Return the square of a number.

# def calculate_area(length, width):
#     """
#     Calculate the area of a rectangle.

#     Args:
#         length: The rectangle's length.
#         width: The rectangle's width.

#     Returns:
#         The area of the rectangle.
#     """
#     return length * width




# def add(a: int, b: int) -> int:
#     return a + b

# result = add(2, 3)
# print(result)  # 5

# print(add(5,5))

# message = "global"
# def outer():
#     message = "enclosing"

#     def inner():
#         print(message)
#         print(len("cat"))

#     inner()

# outer()


message = "global"
def outer():
    message = "enclosing"

    def inner():
        global message
        message = message + "added"
        print(message)
        

    inner()

outer()
