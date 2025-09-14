from app import create_app #fix the runtime error since g only exists in the flask main app and we added the app.app_context()
from db import get_db


app = create_app()

def insert_user(username, email): #function that takes two inputs 
    db = get_db() #opens the database file
    cursor = db.cursor() #creates a cursor object
    #adding a new row to the users table
    cursor.execute(
        "INSERT INTO users (username, email) VALUES (?, ?)",
        (username, email)
    ) 
    db.commit()  #save changes permanently to the db
    print(f"Inserted user: {username}, {email}")



#get all the rows from the users table and prints them
def show_users():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()
    for row in rows:
        print(row)


#script entry point
if __name__ == '__main__':
    '''the line of code above ensures that the code only runs if
    you execute this file directly. if you import into another file
    this block will not run'''
    #running the script
    with app.app_context():
        insert_user("Diana", "diana@example.com")
        insert_user("Cynthia", "cynthia@example.com")
        show_users()
    