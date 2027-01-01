from p3 import connector
connection=connector()
if connection:
    connection.close()