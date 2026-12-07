#Print even number from a range of numbers using for loop
print("Enter range of numbers to print even numbers ")

a = int(input("Enter first number:  "))
b = int(input("Enter second number:  "))

for i in range (a,b+1):
    if i%2==0:
        print(i)
    