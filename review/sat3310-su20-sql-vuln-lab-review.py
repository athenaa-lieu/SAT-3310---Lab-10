# Modules
import sqlite3
# Notes: imports the SQLite3 module functions for Python

# Variables
databasepath = '/home/sat3310/Documents/labs/lab10/data/'
databasefile = 'wireless.dbl'
debug = True
# Note: Sets the database path and filename. Also sets debugging to be on.

# Database Connection
conn = sqlite3.connect(databasepath+databasefile)
cursor = conn.cursor()
# Note: creates the connection to the database

# User input for manufacturer
manufacturer = input("Enter the wireless manufacturer to query: ")
# manufacturer = "Apple"
# manufacturer = "Apple'; CREATE TABLE hacked(Name);--"
# Notes: ask the user for input, or use predefined input

# SQL Statement
sqlcmd = "SELECT * FROM wireless WHERE manuf='%s'" % manufacturer
if debug:
    print("The SQL command is:", sqlcmd)
# Notes: Sets the SQL command and prints out the actual SQL command

cursor.execute( sqlcmd )
# cursor.executescript( sqlcmd )
# Notes: cursor.execute is for ONE SQL command. If you try to inject
# another SQL command, you will get an error: “sqlite3.Warning: You can
# only execute one statement at a time.”
# cursor.executescript allows for multiple SQL commands.
    
# Print Results
results = cursor.fetchall()
print ("Results: ", results)
# Notes: prints the results

# Close Database connection
conn.close()