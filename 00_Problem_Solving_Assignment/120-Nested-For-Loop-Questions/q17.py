# n = int(input("Enter the number of matrix you want: "))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if j%i == 0:
#             print(j, end=" ")
#     print()    

def print_val(name,age=22,job="knights"):
    age+=1
    return name, age, job
a,b,c=print_val("Mayank",17,"Pilot")
print(a,b,c)