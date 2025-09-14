from flask import Flask 
import db
from db import get_db
#from db import init_db


def create_app():
    app = Flask(__name__)   #creates the flask app




    app.teardown_appcontext(db.close_db) #ensures you do not leave database connections opem
    app.cli.add_command(db.init_db_command) # adds the flask command line command to your app





    @app.route('/home')
    def home():    
        return "<p> Welcome Home and congradulations on creating your first database. You got this!!! </p>"

    @app.route('/users')
    def view_users():
        db = get_db()
        cursor = db.execute('SELECT id, username, email FROM users')
        results = cursor.fetchall()
        return f"<h1>The id {[0]['id']} has the name {[0]['username']} and the email {[0]['email']}"




if __name__ == '__main__': 
    #with app.app_context():
        #db.create_all()
    app = create_app()
    app.run(debug = True)


