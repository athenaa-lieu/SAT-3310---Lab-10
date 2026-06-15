# vi ~/Documents/labs/SAT-3310---Lab-10/sat3310-s26-lab10.py

#!/usr/bin/python3

# SAT 3310 - Lab 10
# Created by Athena Lieu (xlieu@mtu.edu)
# Date: June 15th, 2026
# Comments:

# Modules

import sqlite3

# Variables

debug = True

# Create the DB connection

conn = sqlite3.connect('data/wireless.dbl')
cursor = conn.cursor()

# Get user input

manufacturer = input("Enter the manufacturer name: ")

# Make an SQL statement

# Note: The {} is a placeholder for the manufacturer variable.
# The .format() method replaces the {} with the value of the manufacturer variable.
# Note: The single quotes around {} are necessary because the manufacturer is a string value in the SQL statement.
query = "SELECT * FROM wireless WHERE manuf='{}'".format(manufacturer)

# Display the SQL statement

# Note: This is useful for debugging purposes to see the actual SQL command that will be executed.
# If the debug variable is set to True, it will print the SQL command.
# Otherwise, it will not print anything.
if debug:
    print("The SQL command is:", query)

# Execute the SQL statement

cursor.execute(query)

# Display the results

results = cursor.fetchall()

print("\nResults:")
for row in results:
    print(row)

# Close the DB connection

conn.close()

# Some ways user input could be alter the SQL statement:
# 1. SQL Injection: If the user enters a malicious input that includes SQL code,
# it could alter the intended SQL statement and potentially cause harm to the database.
# For example, if the user enters "manufacturer' OR '1'='1",
# the SQL statement would become "SELECT * FROM wireless WHERE manuf='manufacturer' OR '1'='1'",
# which would return all records in the wireless table instead of just those matching the manufacturer.
# 2. Syntax Errors: If the user enters input that includes special characters or is not
# Properly formatted, it could cause syntax errors in the SQL statement.
# For example, if the user enters "manufacturer'; DROP TABLE wireless; --",
# the SQL statement would become "SELECT * FROM wireless WHERE manuf='manufacturer';
# DROP TABLE wireless; --'", which would attempt to drop the wireless table and cause a syntax error.