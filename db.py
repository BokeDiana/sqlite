import sqlite3
from flask import g, current_app
import click 
import os


#creating a database and path to the database
DATABASE = "mydb.db"

#ensure each request uses only one connection
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE) #opening a new connection
        g.db.row_factory = sqlite3.Row # make query results behave like dictionaries
    return g.db

#safely close the db connection after each request
def close_db(e=None):
    db = g.pop("db", None) #removes the db connection from g and returns None if it does not exist
    if db is not None: #checks if connection existed
        db.close()

#initializes the database schema(creates tables, etc) in one go
def init_db():
    db = get_db() #gets a connection to the database
    try:
        with current_app.open_resource("schema.sql") as f:
            db.executescript(f.read().decode("utf8")) #reads all sql statements in schema.sql and executes them (this is hoe tables are created automatically)
        print ("db initialiszed")
    except Exception as e:
        print("error:", e)


#initialize database from the command line 
@click.command("init-db") #defines a flask CLI command called flask init-db
def init_db_command():
    init_db()
    click.echo("Database has been initialized.") 