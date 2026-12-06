
a = int(input("Enter Your age: "))

if a > 100:
    print("Are you still alive?")
elif a >= 18:
    print("You are eligible to vote")
elif a > 13 and a < 18:
    print("Teenagers come back after 4 years")
else:
    print("You are not eligible to vote")
