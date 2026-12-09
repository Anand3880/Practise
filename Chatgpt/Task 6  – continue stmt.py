#Question 3: Skip even numbers
#Write a program that:
#- Prints numbers from 1 to 10.
#- Skips all even numbers.
#- Use continue.

for i in range(1,10+1): 
    if i % 2 ==0:
        continue
    print(i)

    