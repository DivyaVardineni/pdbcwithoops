class login :
    def __init__(self,a,p):
        from db_connections import cursor
        fq="select * from bank"
        cursor.execute(fq)
        userdata=cursor.fetchall()
        for i in userdata:
            if i[2]==a and i[4]==p:
                print(f"login successfull {i[1]}")
                from dashboard import dashboard
                dashboard(i)
                break
            else:
                print("invalid credintials")
            