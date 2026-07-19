print("Welcome to login!")
while True:
    username = input("Enter your Username:")
    password = input("Enter password:")

    if username == "admin" and password == "python123" : 
         print("Login Successful!")
         break
    else:
            print("Invalid credintials!")