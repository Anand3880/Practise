#Count from 1 to 100 using while loop
#Print how many numbers are present between 1 and 100.
#ask for starting and ending number from user and print how many numbers are present between them.
start=int(input("Enter the starting number: "))
end=int(input("Enter the ending number: "))

i=start
count=0
while(i<=end):
    count=count+1
    i=i+1

print("Number of numbers between", start, "and", end, "is:", count)
