from p2 import connector
connection=connector()
if connection:
    connection.close()