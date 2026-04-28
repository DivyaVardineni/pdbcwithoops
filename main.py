print("choose any of below options :")
print("1.register")
print("2.Login")
choice=int(input("enter your option :"))

if choice==1:
    user_name=input("enter user name :")
    acc_number=input("enter user account number :")
    balance=int(input("enter available balance:"))
    password=input("enter your password :")
    confirm_pass=input("re-enter your password : ")
    from register import register
    register(user_name,acc_number,balance,password,confirm_pass)
else:
    acc_number=input("enter user account number :")
    password=input("enter your password :")
    from login import login
    login(acc_number,password)