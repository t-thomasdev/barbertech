import mysql.connector

def conectar ():
 return mysql.connector.connect (
    host = "localhost",
    user = "root",
    password = "09062008",
    database = "barbertech"
)

print(">>")
      
