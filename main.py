print("Library Management System")

username = input("Enter username: ")
password = input("Enter password: ")
try:
    if username == "admin" and password == "1234":
       print("Login successful")
    else:
       print("Invalid login")
except EOFError:
    Username = "jenkins_default"
