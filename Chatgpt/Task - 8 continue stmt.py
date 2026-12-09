#Question 5: Skip multiples of 3
#Write a program that:
#- Prints numbers from 1 to 15.
#- Skips numbers divisible by 3.
#- Use continue.

for i in range(1,16):
    if i % 3 ==0:
        continue 
    print(i)