#count the number of odd numbers b/w two numbers using for loop

print("Enter range of numbers to count odd numbers ")

a = int(input("Enter the starting number: "))
b = int(input("Enter the ending number: "))

count = 0
for i in range(a,b+1):
    if i % 2 != 0:
        count=count+1
print("The number of odd numbers between", a, "and", b, "is:", count)




