user="Student"
Password="Student@123"
a=input("Enter the username:")
p=input("Enter the password:")
username_correct= user==a
password_correct= Password==p
login_success=username_correct and password_correct
print("Login Successful:",login_success)
