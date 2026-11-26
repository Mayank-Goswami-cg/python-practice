s = input("Enter a sentance: ").strip().split()
count = 0
x = ""
y = ""
z=0
for i in s:
    if z==0:
        x=i
        y=i
        z+=1
        continue
    if len(i)>len(x):
        x=i
    elif len(i)<len(y):
        y=i
print(f"The largest word is {x} and the smallest word is :{y}")
    
    

