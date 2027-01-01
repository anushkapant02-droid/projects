import mysql.connector
def connector():
    try:
        connection=mysql.connector.connect(   
            host='localhost',
            user='root',
            password='mysql2024',
            database='expense_management'
        )
        print("connected succesfully!!")
        return connection
    except mysql.connector.Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None           