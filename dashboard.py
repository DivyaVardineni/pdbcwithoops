class dashboard:
    def __init__(self,i):
       print(f"welcome to dashboard {i[1]}")

       print("choose a option below ")
       print("1.withdraw")
       print("2.deposite")
       print("3.check balance")
       print("4.exit")

       choice=int(input("enter your choice :"))

       if choice==1:
           def withdraw(p,amt):
               nonlocal i
               if p==i[4]:
                   if amt<i[3] and amt>0:
                       i=list(i)
                       i[3]-=amt
                       print("available balance after debit:",i[3])
                       update="update bank set balance=%s where account_number=%s "
                       data=(i[3],i[2])
                       from db_connections import cursor,conn
                       cursor.execute(update,data)
                       conn.commit()
                       print("updated successfully")
                   else:
                       print("insufficient balance")
               else:
                   print("Incorrect password")
    
           withdraw(input("enter your password:"),int(input("enter withdraw amount :")))     
                       
       elif choice==2:
           def withdraw(dp,damt):
               nonlocal i
               if dp==i[4]:
                   if  damt>0:
                       i=list(i)
                       i[3]+=damt
                       print("available balance after credit:",i[3])
                       update="update bank set balance=%s where account_number=%s "
                       data=(i[3],i[2])
                       from db_connections import cursor,conn
                       cursor.execute(update,data)
                       conn.commit()
                       print("updated successfully")
                   else:
                       print("invalid deposite")
               else:
                   print("Incorrect password")
    
           withdraw(input("enter your password:"),int(input("enter deposite amount :")))
       elif choice==3:
           def check_balance(password):
               if password==i[4]:
                   print("balance is:",i[3])
               else:
                   print("invalid password")
           check_balance(input("enter your password:"))
       else:
           pass
                     
       

         
