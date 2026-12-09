#Question 7: Password attempts

#Write a program that:
#- Allows a user to enter a password.
#- If the password is "python123", stop the loop using break.
#- Otherwise, ask again.

for i in range(9):
    password = input("Enter the password: ")
    if password =="Naandha toppu":
        print("password Granted")
        break
    else:
        print("Re- enter the password correctly")
