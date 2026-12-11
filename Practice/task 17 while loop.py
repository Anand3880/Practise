#Find the sum of even numbers from 1 to 20

i=1
sum = 0
while(i<=20):
    if(i % 2 == 0):
        sum=sum+i
        i=i+1
    else:
        i=i+1
    
print("Sum of even numbers from 1 to 20 is:",sum)
