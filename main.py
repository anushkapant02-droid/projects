from p3 import connector
def register_users():
    while True:
        choice=input("Do you want to register a new user? (yes/no): ")
        if choice.lower() != "yes":
            print("User registration cancelled.")
            return                                 #return immediately exits the current function.
        a=connector()
        if a is None:
            print("Failed to connect to the database.")
            return      
        name=input("Enter your name: ")
        email=input("enter your email :")
        password=input("enter your password :")
        b=a.cursor()                               #cursor is sql command executer.
        query = """insert into users (name, email, password) values (%s, %s, %s)"""
        values=(name,email,password)
        b.execute(query,values)
        a.commit()                                 #commit() is used to save the data permannently in the database.
        print("user registered successfully!!")
        a.close()
        b.close()

'''def register_users():
    a = connector()
    # Ask connector() for a connection
    if a is None:
        # Check whether connector() failed
        print("Failed to connect")
        return
        # STOP register_users()
        # We don't need to return any value'''

def login_users():
    while True:
        choice=input("Do you want to login? (yes/no): ")
        if choice.lower() != "yes":
            print("Login cancelled.")
            return
        a=connector()
        if a is None:
            print("Failed to connect to the database.")
            return       #is used to stop the execution of the current function and return control to the caller.
        email=input("enter your email :")
        password=input("enter your password :")
        b=a.cursor()
        query = """select * from users where email=%s and password=%s"""
        values=(email,password)
        b.execute(query,values)
        user=b.fetchone()      #used to retrieve a specific row from the result set of a query.
        user_id = None          
        if user:
            print("Login successful!")
            print(f"Welcome, {user[1]}!")           #assuming the name is in the second column
            user_id = user[0]  
        else:
            print("Invalid email or password.") 
        b.close()
        a.close()
        return user_id
register_users()
user_id = login_users()

def expense(user_id):
    while True:
        choice=input("do you want to add expense? (yes/no):")
        if choice.lower()!="yes":
            print("Expense addition cancelled.")
            return
        a=connector()
        if a is None:
            print("failed to connect to the database.")
            return
        expense_name=input("enter expense name :")
        category=input("enter category :")
        try:
            amount=float(input("enter amount :"))
        except ValueError:
            print("Invalid input. Please enter a valid number for amount.")
            continue
        expense_date=input("enter expense date (YYYY-MM-DD):")
        b=a.cursor()
        query="""insert into expenses(user_id,expense_name,category,amount,expense_date)values(%s,%s,%s,%s,%s)"""
        values=(user_id,expense_name,category,amount,expense_date)
        b.execute(query,values)
        a.commit()
        print("expense added successfully")
        b.close()
        a.close()
if user_id is not None:
    expense(user_id)             #Only allow the user to add expenses if they successfully logged in.

def view_expenses(user_id):
    while True:
        choice=input("do you want to view expenses?(yes/no):")
        if choice.lower()!="yes":
            print("cancelled viewing expenses.")
            return
        a=connector()
        if a is None:
            print("failed to connect to the datatbase.")
            return
        b=a.cursor()
        query="select expense_id,expense_name,category,amount,expense_date from expenses where user_id=%s"
        values=(user_id,)
        b.execute(query,values)
        expenses=b.fetchall()          #fetchall() retrieves all the rows from the result set of a query.
        if expenses:
            print("your expenses are :")
            for i in expenses:
                print(f"id : {i[0]}",
                      f"expense name : {i[1]},",
                      f"category : {i[2]},",
                      f"amount : {i[3]},",
                      f"expense date : {i[4]}")
        else:
            print("no expenses found.")
        b.close()
        a.close()
if user_id is not None:
    view_expenses(user_id)

def expense_update(user_id):
    while True:
        choice=input("do you want to update expense? (yes/no):")
        if choice.lower()!="yes":
            print("expense update cancelled.")
            return
        a=connector()
        if a is None:
            print("failed to connect to the database.")
            return
        expense_id=int(input("enter expense id to update :"))
        expense_name=input("enter new expense name :")
        category=input("enter new category :")
        try:
            amount=float(input("enter new amount :"))
        except ValueError:
            print("invalid input. Please enter a valid number for amount.")
            a.close()
            return
        expense_date=input("enter new expense date (YYYY-MM-DD):")
        b=a.cursor()
        query="update expenses set expense_name=%s,category=%s,amount=%s,expense_date=%s where expense_id=%s and user_id=%s"
        values=(expense_name,category,amount,expense_date,expense_id,user_id)
        b.execute(query,values)
        a.commit()
        if b.rowcount > 0:        #How many rows did my SQL command change?
            print("expense updated successfully.")
        else:
            print("no expense found with the given id for this user.")
        b.close()
        a.close()
if user_id is not None:
    expense_update(user_id)

def expense_delete(user_id):
    while True:
        choice=input("do you want to delete expense? (yes/no):")
        if choice.lower()!="yes":
            print("expense deletion cancelled.")
            return
        a=connector()
        if a is None:
            print("failed to connect to the database.")
            return 
        expense_id=int(input("enter expense id to delete :"))
        b=a.cursor()
        query="delete from expenses where expense_id=%s and user_id=%s"
        values=(expense_id,user_id)
        b.execute(query,values)
        a.commit()
        if b.rowcount > 0:
            print("expense deleted successfully.")
        else:
            print("no expense found with the given id for this user.")
        b.close()
        a.close()
if user_id is not None:
    expense_delete(user_id)

def search_expense(user_id):
    while True:
        choice=input("do you want to search expense? (yes/no):")
        if choice.lower()!="yes":
            print("expense search cancelled.")
            return
        a=connector()
        if a is None:
            print("failed to connect to the database.")
            return
        search_term=input("enter expense name or category to search :")
        b=a.cursor()
        query = """SELECT *FROM expenses WHERE user_id = %s AND expense_name LIKE %s"""
        values = (user_id, "%" + search_term + "%")
        b.execute(query,values)
        expenses=b.fetchall()
        if expenses:
            print("search results:")
            for i in expenses:
                print(f"id : {i[0]}",
                      f"expense name : {i[1]},",
                      f"category : {i[2]},",
                      f"amount : {i[3]},",
                      f"expense date : {i[4]}")
        else:
            print("no expenses found matching the search criteria.")
        b.close()
        a.close()
if user_id is not None:
    search_expense(user_id)

def total_spending(user_id):
    while True:
        choice=input("do you want to view total spending? (yes/no):")
        if choice.lower()!="yes":
            print("total spending view cancelled.")
            return
        a = connector()
        if a is None:
            print("Failed to connect to the database.")
            return
        b = a.cursor()
        query = """SELECT SUM(amount)FROM expenses WHERE user_id = %s"""
        values = (user_id,)
        b.execute(query, values)
        total = b.fetchone()
        if total[0] is None:
            print("No expenses found.")
        else:
            print("Total spending:", total[0])
        b.close()
        a.close()
if user_id is not None:
    total_spending(user_id)

