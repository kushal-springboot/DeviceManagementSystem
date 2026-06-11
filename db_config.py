import mysql.connector

def connect_db():

  connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="device_management"
    
  )

  return connection