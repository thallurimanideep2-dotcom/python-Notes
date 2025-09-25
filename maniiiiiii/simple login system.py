correct_username = "swatej"
correct_password = "420"

for attempts in range(3):
    username = input("enter username:")
    password = input("enter password:")

    if username == correct_username and password == correct_password:
        print("login successfull")
        break

    else:
        print("invalid username or password. try again")
else:
    print("too many failed attempts. Access denied")