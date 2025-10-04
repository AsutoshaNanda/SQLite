import sqlite3

# Connect a Database
conn = sqlite3.connect('customers.db')

# Cursor instance

c = conn.cursor()

# Create a Table

c.execute('''
          CREATE TABLE customers(
              first_name DATATYPE,
              last_name DATATYPE,
              email DATATYPE
          )
          ''')

# Commit the changes

conn.commit()

# close the connection

conn.close()