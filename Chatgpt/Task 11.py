#Question 8: Print only numbers greater than 5

#Write a program that:
#- Loops from 1 to 10.
#- Skips numbers less than or equal to 5.
#- Prints the remaining numbers using continue.

for i in range(1,11):
    if i<=5:
        continue
    print(i)