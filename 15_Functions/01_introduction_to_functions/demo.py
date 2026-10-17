# a = int(input("Enter first number: "))
# b = int(input("Enter Second number: "))
# def Addition():
#     print("\tAddition is: ",a+b)
# def Substraction():
#     print("\tSubstraction is: ",a-b)
# def Multiplication():
#     print("\tMultiplication is: ",a*b)
# def Floor_division():
#     print("\tFloor Division is: ",a//b)
# fun = int(input("Enter your choice:\n\t1 ==> Addition\n\t2 ==> Substraction\n\t3 ==> Multiplication\n\t4 ==> Floor Division: "))

# match fun:
#     case 1:
#         Addition()
#     case 2:
#         Substraction()
#     case 3:
#         Multiplication()
#     case 4:
#         Floor_division()


# A = int(input("Enter a number: "))
# def even():
#     if A%2==0:
#         print(A,"is even")
# def odd():
#     if A%2!=0:
#         print(A,"is odd")
# def prime():
#     prime = True

#     for i in range(2,A):
#         if A % i == 0:
#             prime = False

#     if prime:
#         print(A,"is a prime number")
#     else :
#         print("Not a Prime number")
        
# prime()
# odd()
# even()


# 13. Coding Practice Problems

# #1
# def greet():
#     print("Hello, Python!")
# greet()

# #2
# name=input("Enter your name: ")
# def show_name():
#     print(name)
# show_name()
# show_name()
# show_name()

# #3
# def print_line():
#     print("--------------------")
# print_line()
# print("My name is Mayank")
# print_line()

# #4
# def show_rules():
#     print("Keep Silence\nDon't argue with your faculties\nMaintain Descipline")
# show_rules()

# #5 
# def show_square():
#     print("* * * * *\n* * * * *\n* * * * *\n* * * * *\n* * * * *")
# show_square()

# #6
# def show_menu():
#     print("Coffee --> ₹50")
# choice = 1
# Balance = 30000
# while choice != 0:

    

#     choice=int(input("Enter your choice:\n\t0 ==> Exit\n\t1 ==> Check Balance\n\t2 ==> Credit Balance\n\t3 ==> Debit Balance: "))

#     def check_balance():
#         global Balance
#         print("Your Updated Balance is: ",Balance)

#     def credit_balance():
#         global Balance 
#         credit = int(input("Enter the amount to be credited: "))
#         Balance += credit
#         print("Amount credited now your updated balance is: ", Balance)
#     def debit_balance():
#         global Balance
#         debit = int(input("Enter the amount to be debited: "))
#         Balance -= debit
#         if debit<Balance:
#             print("Amount debited now your updated banace is:", Balance-debit)
#         else :
#             print("Debit amount cannot be greater than balance amount")

#     match choice:
#         case 1:
#             check_balance()
#         case 2:
#             credit_balance()
#         case 3:
#             debit_balance()
#         case 0:
#             print("Thanks to visit out Bank. Visit Again!!")
#             print("Successfully Exited")
#             break
#         case _:
#             print("Invalid input")

# a= int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))

# def add(a,b):
#     addition = a+b
#     return addition
# def sub(a,b):
#     subtraction = a-b
#     return subtraction
# def mult(a,b):
#     multiplication = a*b
#     return multiplication

# print(mult(sub(add(a,b),c),b))

# a= int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# def calculate(a,b):
#     return a+b,a-b

# total, difference = calculate(a,b)

# print(f"Total of that two numbers is: {total} and difference is: {difference}")



    
    