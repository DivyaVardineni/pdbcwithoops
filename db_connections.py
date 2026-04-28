import mysql.connector

conn= mysql.connector.connect(
    host="localhost",
    user="root",
    database="pdbc",
    password="Divya@801"
)
cursor=conn.cursor()
print("connection successfull")