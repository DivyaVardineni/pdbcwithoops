class register :
    def __init__(self,n,a,b,p,cp):
        tc="""create table if not exists bank (
        ID int primary key auto_increment,
        User_Name varchar(50) not null unique,
        account_number varchar(16) not null,
        balance decimal(10,2) not null,
        password varchar(16) not null
        )"""
        
        from db_connections import cursor,conn
        cursor.execute(tc)
        print("table created successfully")


        if p==cp:
            indata="""insert into bank (User_Name,account_number,balance,password) values(%s,%s,%s,%s) """
            data=(n,a,b,p)
            cursor.execute(indata,data)
            conn.commit()
            print("user registered successfully")
            if True:
                acc_number=input("enter user account number :")
                password=input("enter your password :")
                from login import login
                login(acc_number,password)
        else:
            print("please check your password")


        
    
