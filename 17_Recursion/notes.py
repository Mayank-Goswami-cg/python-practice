# # def counter_fun(count):
# #     count += 1
# #     if count==91:
# #         return count
# #     return(counter_fun(count))
# # print(counter_fun(1))

# count = 0
# def con_fun(n):
#     global count
#     count += n
#     if n == -10:
#         return count
#     return con_fun(n-1)

# print(con_fun(10))

# def factorial(n):
#     if n == 0:
#         return 1

#     return n * factorial(n - 1)

# print(factorial(5))

# def digit_sum(n):
#     if n < 10:
#         return n

#     return n % 10 + digit_sum(n // 10)

# print(digit_sum(472))
# print(digit_sum(8))

# Q1 What are the two main parts of a recursive function?

# There are two main parts of recursion :
# Which are as follows:-

# (i) Base Case: It guides the function when to stop.
# (ii) Recursive Case: It is used to call the function again with a smaller or simpler problem

# Q2 What can happen if a base case is missing or unreachable?

# When the base case is missing or unreacheble the function shows RecursiveError

# Q3 Why does return n + sum_to(n - 1) work, but n + sum_to(n - 1) alone not work?

# If we don't use return then the output of function will be none. i don't know this answer is correct or not!

# Q4 In a function, does code after a recursive call run before or after the deeper call finishes?

# The code written after recursive call will run after the deeper cal finishes.

# Q5 Why can the simple recursive Fibonacci function be slow for large inputs?

count = 1
def lab3(n):
    global count
    if n == 0 :
        return 0
    
    
    print(f"n:{n} and count: {count}")
    count += 1
    return lab3(n-1)


print(lab3(5))