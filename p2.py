import mysql.connector
def connector():
    try:
        connection=mysql.connector.connect(   #You can think of connection as the active link between Python and MySQL.
            host='localhost',
            user='root',
            password='your_password',
            database='expense_management'
        )
        print("connected succesfully!!")
        return connection
    except mysql.connector.Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None           #connection will be None if the connection fails, allowing the calling code to handle the failure gracefully.

'''def give_number():
    number = 50
    return number
x = give_number()
After this:
x
contains:
50'''


'''So remember:
return connection
➡️ connection worked → give the connection back
return None
➡️ connection failed → give nothing back'''


'''def connector():
    try:
        connection = mysql.connector.connect(...)
        # Creates a connection
        return connection
        # SUCCESS → give the connection to the caller
    except mysql.connector.Error:
        return None
        # FAILURE → tell the caller that there is no connection'''