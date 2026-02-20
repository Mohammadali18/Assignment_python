username1 = "Ritika"
password = 123

ct = 0

while ct < 3:
    user = input("Enter username: ")
    pass1 = int(input("Enter password: "))

    if username1 == user and password == pass1:
        print("Yes, match ")
        break
    else:
        print("Wrong credentials ")
        ct += 1

if ct == 3:
    print("Account locked ")